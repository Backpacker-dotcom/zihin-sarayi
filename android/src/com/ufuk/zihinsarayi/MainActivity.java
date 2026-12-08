package com.ufuk.zihinsarayi;

import android.app.Activity;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInfo;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.print.PrintAttributes;
import android.print.PrintDocumentAdapter;
import android.print.PrintManager;
import android.provider.MediaStore;
import android.speech.tts.TextToSpeech;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public class MainActivity extends Activity {
    private static final String APP_HOST = "backpacker-dotcom.github.io";
    private static final String APP_URL = "https://backpacker-dotcom.github.io/zihin-sarayi/";
    private static final String REMOTE_HTML = "https://backpacker-dotcom.github.io/zihin-sarayi/index.html";

    private WebView webView;
    private TextToSpeech tts;
    private volatile int ttsState = 0; // 0=pending, 1=ready, -1=initErr, -2=langErr

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        webView = new WebView(this);
        webView.setBackgroundColor(Color.parseColor("#FAF6F0"));
        setContentView(webView);

        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);

        initTts();

        webView.addJavascriptInterface(new Bridge(), "AndroidTTS");
        webView.setWebChromeClient(new WebChromeClient());
        webView.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri == null) return false;
                String scheme = uri.getScheme();
                String host = uri.getHost();
                if ("https".equalsIgnoreCase(scheme) && APP_HOST.equalsIgnoreCase(host)) {
                    String path = uri.getPath();
                    if (path != null && path.startsWith("/zihin-sarayi/") && !path.endsWith(".apk")) {
                        return false;
                    }
                }
                openExternal(uri.toString());
                return true;
            }

            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri != null
                        && "GET".equalsIgnoreCase(request.getMethod())
                        && "https".equalsIgnoreCase(uri.getScheme())
                        && APP_HOST.equalsIgnoreCase(uri.getHost())) {
                    String path = uri.getPath();
                    if ("/zihin-sarayi".equals(path)
                            || "/zihin-sarayi/".equals(path)
                            || "/zihin-sarayi/index.html".equals(path)) {
                        WebResourceResponse resp = loadAppHtml();
                        if (resp != null) return resp;
                    }
                }
                return super.shouldInterceptRequest(view, request);
            }
        });

        String startUrl = APP_URL;
        Intent intent = getIntent();
        if (intent != null && intent.getDataString() != null
                && intent.getDataString().startsWith(APP_URL)) {
            startUrl = intent.getDataString();
        }
        webView.loadUrl(startUrl);
    }

    private void initTts() {
        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() {
            @Override
            public void onInit(int status) {
                if (status != TextToSpeech.SUCCESS) {
                    ttsState = -1;
                    return;
                }
                int r = tts.setLanguage(Locale.US);
                if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
                    r = tts.setLanguage(Locale.UK);
                }
                if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
                    ttsState = -2;
                } else {
                    ttsState = 1;
                }
            }
        });
    }

    /**
     * Loads the latest index.html from GitHub Pages when online and caches it locally;
     * falls back seamlessly to the cached copy or bundled asset when offline — always
     * under the same https://backpacker-dotcom.github.io origin so localStorage/IndexedDB stay intact.
     */
    private WebResourceResponse loadAppHtml() {
        File cacheFile = new File(getFilesDir(), "cached_index.html");
        byte[] bytes = fetchRemoteHtml();
        if (bytes != null) {
            writeAtomic(cacheFile, bytes);
        } else if (cacheFile.exists() && cacheFile.length() > 10000) {
            bytes = readFileBytes(cacheFile);
        }
        if (bytes == null) {
            bytes = readAssetBytes("index.html");
        }
        if (bytes == null) return null;

        Map<String, String> headers = new HashMap<>();
        headers.put("Cache-Control", "no-store");
        return new WebResourceResponse(
                "text/html",
                "UTF-8",
                200,
                "OK",
                headers,
                new ByteArrayInputStream(bytes)
        );
    }

    private byte[] fetchRemoteHtml() {
        HttpURLConnection conn = null;
        try {
            URL url = new URL(REMOTE_HTML);
            conn = (HttpURLConnection) url.openConnection();
            conn.setConnectTimeout(4000);
            conn.setReadTimeout(6000);
            conn.setUseCaches(false);
            conn.setRequestProperty("Cache-Control", "no-cache");
            if (conn.getResponseCode() != 200) return null;

            byte[] data = readAll(conn.getInputStream());
            if (data.length < 10000) return null;
            String head = new String(data, 0, Math.min(data.length, 512), StandardCharsets.UTF_8);
            if (!head.contains("<!DOCTYPE html>") || !head.contains("Solis")) {
                // Accept any valid Solis/Zihin Sarayi HTML document, reject captive portals
                if (!head.contains("<!DOCTYPE html>") || !head.contains("Content-Security-Policy")) {
                    return null;
                }
            }
            return data;
        } catch (Exception ignored) {
            return null;
        } finally {
            if (conn != null) conn.disconnect();
        }
    }

    private void writeAtomic(File target, byte[] data) {
        File tmp = new File(target.getParentFile(), target.getName() + ".tmp");
        try (FileOutputStream fos = new FileOutputStream(tmp)) {
            fos.write(data);
            fos.flush();
            if (!tmp.renameTo(target)) {
                try (FileOutputStream fos2 = new FileOutputStream(target)) {
                    fos2.write(data);
                }
                tmp.delete();
            }
        } catch (Exception ignored) {
            tmp.delete();
        }
    }

    private byte[] readFileBytes(File f) {
        try (FileInputStream fis = new FileInputStream(f)) {
            return readAll(fis);
        } catch (Exception e) {
            return null;
        }
    }

    private byte[] readAssetBytes(String name) {
        try (InputStream is = getAssets().open(name)) {
            return readAll(is);
        } catch (Exception e) {
            return null;
        }
    }

    private byte[] readAll(InputStream is) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream(65536);
        byte[] buf = new byte[16384];
        int n;
        while ((n = is.read(buf)) != -1) {
            out.write(buf, 0, n);
        }
        return out.toByteArray();
    }

    private void openExternal(String url) {
        try {
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(url));
            startActivity(i);
        } catch (Exception ignored) {
        }
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (webView == null) {
            super.onBackPressed();
            return;
        }
        webView.evaluateJavascript("typeof goBack==='function'&&goBack()", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String value) {
                if (!"true".equals(value)) {
                    if (webView.canGoBack()) {
                        webView.goBack();
                    } else {
                        finish();
                    }
                }
            }
        });
    }

    @Override
    protected void onDestroy() {
        if (tts != null) {
            try {
                tts.stop();
                tts.shutdown();
            } catch (Exception ignored) {
            }
        }
        super.onDestroy();
    }

    private class Bridge {
        @JavascriptInterface
        public String speak(String text, float rate) {
            if (tts == null || ttsState == -1) return "init";
            if (ttsState == -2) return "lang";
            try {
                float r = rate > 0.2f && rate < 3.0f ? rate : 0.9f;
                tts.setSpeechRate(r);
                int res = tts.speak(text == null ? "" : text, TextToSpeech.QUEUE_FLUSH, null, "solis_tts");
                return res == TextToSpeech.SUCCESS ? "ok" : "speak";
            } catch (Exception e) {
                return "speak";
            }
        }

        @JavascriptInterface
        public void print(final String title) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    try {
                        PrintManager pm = (PrintManager) getSystemService(Context.PRINT_SERVICE);
                        if (pm == null || webView == null) return;
                        String job = (title == null || title.trim().isEmpty()) ? "Solis" : title.trim();
                        PrintDocumentAdapter adapter = webView.createPrintDocumentAdapter(job);
                        pm.print(job, adapter, new PrintAttributes.Builder().build());
                    } catch (Exception ignored) {
                    }
                }
            });
        }

        @JavascriptInterface
        public String save(String name, String mime, String text) {
            String safeName = (name == null ? "solis-dosya.txt" : name).replaceAll("[^A-Za-z0-9._-]", "_");
            String safeMime = (mime == null || mime.trim().isEmpty()) ? "application/octet-stream" : mime;
            byte[] data = (text == null ? "" : text).getBytes(StandardCharsets.UTF_8);
            try {
                if (Build.VERSION.SDK_INT >= 29) {
                    ContentValues cv = new ContentValues();
                    cv.put(MediaStore.Downloads.DISPLAY_NAME, safeName);
                    cv.put(MediaStore.Downloads.MIME_TYPE, safeMime);
                    cv.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                    ContentResolver cr = getContentResolver();
                    Uri uri = cr.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv);
                    if (uri == null) return "err";
                    try (OutputStream os = cr.openOutputStream(uri)) {
                        if (os == null) return "err";
                        os.write(data);
                    }
                    return "ok:" + safeName;
                } else {
                    File dir = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
                    if (dir == null) dir = getFilesDir();
                    File out = new File(dir, safeName);
                    try (FileOutputStream fos = new FileOutputStream(out)) {
                        fos.write(data);
                    }
                    return "ok:" + out.getName();
                }
            } catch (Exception e) {
                return "err";
            }
        }

        @JavascriptInterface
        public String version() {
            try {
                PackageInfo pi = getPackageManager().getPackageInfo(getPackageName(), 0);
                return pi.versionName != null ? pi.versionName : "6.0";
            } catch (Exception e) {
                return "6.0";
            }
        }

        @JavascriptInterface
        public String night() {
            try {
                int m = getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK;
                return m == android.content.res.Configuration.UI_MODE_NIGHT_YES ? "1" : "0";
            } catch (Exception e) {
                return "0";
            }
        }

        @JavascriptInterface
        public void bars(final String mode) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    try {
                        boolean dark = "dark".equals(mode);
                        int c = Color.parseColor(dark ? "#161311" : "#FAF6F0");
                        android.view.Window w = getWindow();
                        w.setStatusBarColor(c);
                        w.setNavigationBarColor(c);
                        if (webView != null) webView.setBackgroundColor(c);
                        android.view.View d = w.getDecorView();
                        int f = d.getSystemUiVisibility();
                        if (dark) {
                            f &= ~android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
                        } else {
                            f |= android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
                        }
                        if (Build.VERSION.SDK_INT >= 26) {
                            if (dark) {
                                f &= ~android.view.View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
                            } else {
                                f |= android.view.View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
                            }
                        }
                        d.setSystemUiVisibility(f);
                    } catch (Exception e) {
                        // çubuk rengi değişmezse uygulama çalışmaya devam eder
                    }
                }
            });
        }

        @JavascriptInterface
        public void open(String url) {
            if (url != null && (url.startsWith("https://") || url.startsWith("http://"))) {
                openExternal(url);
            }
        }
    }
}
