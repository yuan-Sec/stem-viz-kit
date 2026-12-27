// 科学可视化课堂 · Android WebView 壳（纯离线）
// 首次启动把 assets/www.zip 解压到应用私有目录，再用 WebView 加载 总目录.html。
// 处理：target=_blank / window.open 同窗口跳转 + 返回键回退、JS 弹窗、课堂模式全屏（沉浸式）、外部链接。
package com.yuansec.stemviz;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.DialogInterface;
import android.content.Intent;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.util.Log;
import android.view.Gravity;
import android.view.View;
import android.view.WindowManager;
import android.webkit.ConsoleMessage;
import android.webkit.JavascriptInterface;
import android.webkit.JsResult;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.TextView;

import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public class MainActivity extends Activity {
    private static final String TAG = "StemVizKit";
    private static final String ASSET_ZIP = "www.zip";
    private static final String HOME_FILE = "总目录.html";
    private static final int VERSION_CODE = 140; // 必须与 AndroidManifest.xml 的 versionCode 一致

    private FrameLayout root;
    private WebView web;
    private TextView loading;
    private File baseDir;
    private boolean immersive = false;

    // 注入到每个页面的兼容脚本：window.open / target=_blank 改为同窗口打开；
    // 让课堂模式的 requestFullscreen / exitFullscreen 走原生沉浸式全屏。
    private static final String SHIM_JS =
        "(function(){" +
        " if (window.__stemShim) return; window.__stemShim = true;" +
        " try {" +
        "  window.open = function(u){ if (u) { try { var a = new URL(String(u), location.href);" +
        "    if (/^file:/i.test(a.protocol)) { location.href = a.href; }" +
        "    else if (/^https?:/i.test(a.protocol)) { window.StemApp.openExternal(a.href); } } catch(e) {} } return null; };" +
        "  document.addEventListener('click', function(e){" +
        "    var t = e.target; var a = (t && t.closest) ? t.closest('a[target=\"_blank\"]') : null;" +
        "    if (a && a.href) { e.preventDefault(); window.open(a.href); } }, true);" +
        " } catch(e) {}" +
        " try { Object.defineProperty(document, 'fullscreenElement', { configurable: true, get: function(){ return window.__stemFS ? document.documentElement : null; } }); } catch(e) {}" +
        " try {" +
        "  var req = function(){ window.__stemFS = true; try { window.StemApp.setFullscreen(true); } catch(e) {} return Promise.resolve(); };" +
        "  var ex  = function(){ window.__stemFS = false; try { window.StemApp.setFullscreen(false); } catch(e) {} return Promise.resolve(); };" +
        "  document.documentElement.requestFullscreen = req; document.exitFullscreen = ex; document.documentElement.exitFullscreen = ex;" +
        " } catch(e) {}" +
        "})();";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(0xff1a1814);
        getWindow().setNavigationBarColor(0xff1a1814);

        root = new FrameLayout(this);
        root.setBackgroundColor(0xfff7f6f2);
        web = new WebView(this);
        web.setBackgroundColor(0xfff7f6f2);
        root.addView(web, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));

        loading = new TextView(this);
        loading.setText("正在准备 307 个互动工具…");
        loading.setTextColor(0xff2a5c8f);
        loading.setTextSize(16);
        loading.setGravity(Gravity.CENTER);
        root.addView(loading, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        setContentView(root);

        if (Build.VERSION.SDK_INT >= 19) {
            WebView.setWebContentsDebuggingEnabled(false);
        }
        configureWebView();

        final Bundle state = savedInstanceState;
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    File home = ensureExtracted();
                    final String url = Uri.fromFile(new File(home, HOME_FILE)).toString();
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            loading.setVisibility(View.GONE);
                            if (state != null && web.restoreState(state) != null) {
                                // 恢复旋转前的页面
                            } else {
                                web.loadUrl(url);
                            }
                        }
                    });
                } catch (final Throwable e) {
                    Log.e(TAG, "prepare failed", e);
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            loading.setText("初始化失败：" + e.getMessage() + "\n请卸载后重新安装");
                        }
                    });
                }
            }
        }, "stem-viz-prepare").start();
    }

    private void configureWebView() {
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(true);
        s.setAllowContentAccess(false);
        s.setAllowFileAccessFromFileURLs(true);
        s.setAllowUniversalAccessFromFileURLs(true);
        s.setUseWideViewPort(true);
        s.setLoadWithOverviewMode(true);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setDisplayZoomControls(false);
        s.setTextZoom(100);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setJavaScriptCanOpenWindowsAutomatically(true);
        s.setCacheMode(WebSettings.LOAD_NO_CACHE);
        s.setBlockNetworkLoads(true); // 纯离线：不发起任何网络请求
        s.setGeolocationEnabled(false);
        if (Build.VERSION.SDK_INT >= 21) {
            s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        }

        web.addJavascriptInterface(new Bridge(), "StemApp");

        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                return handleUrl(url);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return handleUrl(request.getUrl().toString());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                if (url != null && url.startsWith("file:")) {
                    view.evaluateJavascript(SHIM_JS, null);
                }
            }

            @Override
            public void onReceivedError(WebView view, int errorCode, String description, String failingUrl) {
                showErrorPage(failingUrl);
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
                if (request != null && request.isForMainFrame()) {
                    showErrorPage(request.getUrl().toString());
                }
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onConsoleMessage(ConsoleMessage msg) {
                Log.d(TAG, msg.message() + " @" + msg.sourceId() + ":" + msg.lineNumber());
                return true;
            }

            @Override
            public boolean onJsAlert(WebView view, String url, String message, final JsResult result) {
                new AlertDialog.Builder(MainActivity.this)
                        .setTitle("提示")
                        .setMessage(message)
                        .setPositiveButton("确定", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.confirm(); }
                        })
                        .setOnCancelListener(new DialogInterface.OnCancelListener() {
                            @Override public void onCancel(DialogInterface d) { result.cancel(); }
                        })
                        .show();
                return true;
            }

            @Override
            public boolean onJsConfirm(WebView view, String url, String message, final JsResult result) {
                new AlertDialog.Builder(MainActivity.this)
                        .setTitle("提示")
                        .setMessage(message)
                        .setPositiveButton("确定", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.confirm(); }
                        })
                        .setNegativeButton("取消", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.cancel(); }
                        })
                        .setOnCancelListener(new DialogInterface.OnCancelListener() {
                            @Override public void onCancel(DialogInterface d) { result.cancel(); }
                        })
                        .show();
                return true;
            }
        });
    }

    /** 返回 true 表示已由原生代码处理（阻止 WebView 自行跳转）。 */
    private boolean handleUrl(String url) {
        if (url == null) return true;
        if (url.startsWith("about:") || url.startsWith("data:") || url.startsWith("blob:")) return false;
        if (url.startsWith("file:")) {
            // 只允许停留在解压出来的站点目录内
            String path = Uri.parse(url).getPath();
            if (path != null && baseDir != null) {
                try {
                    if (new File(path).getCanonicalPath().startsWith(baseDir.getCanonicalPath())) {
                        return false;
                    }
                } catch (IOException ignored) { }
            }
            return true;
        }
        if (url.startsWith("http://") || url.startsWith("https://") || url.startsWith("mailto:")) {
            openExternal(url);
        }
        return true;
    }

    private void openExternal(String url) {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
        } catch (ActivityNotFoundException e) {
            Log.w(TAG, "no app to open " + url);
        } catch (Exception e) {
            Log.w(TAG, "openExternal failed", e);
        }
    }

    private void showErrorPage(String failedUrl) {
        if (baseDir == null) return;
        try {
            String home = Uri.fromFile(new File(baseDir, HOME_FILE)).toString();
            String html = "<!doctype html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
                    + "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
                    + "<style>body{margin:0;background:#f7f6f2;color:#1a1814;font:15px/1.7 sans-serif;"
                    + "display:flex;align-items:center;justify-content:center;min-height:90vh;text-align:center}"
                    + ".b{max-width:320px;padding:20px}h1{font-size:18px;color:#2a5c8f}"
                    + "a{display:inline-block;margin-top:12px;padding:10px 22px;border-radius:10px;"
                    + "background:#2a5c8f;color:#fff;text-decoration:none}</style></head><body><div class=\"b\">"
                    + "<h1>页面没有加载成功</h1><p>该页面是离线内置内容，请点下方按钮返回总目录。</p>"
                    + "<a href=\"" + home + "\">返回总目录</a></div></body></html>";
            web.loadDataWithBaseURL(home, html, "text/html", "utf-8", home);
        } catch (Exception e) {
            Log.w(TAG, "showErrorPage failed", e);
        }
    }

    private class Bridge {
        @JavascriptInterface
        public void setFullscreen(final boolean on) {
            runOnUiThread(new Runnable() {
                @Override public void run() { applyImmersive(on); }
            });
        }

        @JavascriptInterface
        public void openExternal(final String url) {
            runOnUiThread(new Runnable() {
                @Override public void run() { MainActivity.this.openExternal(url); }
            });
        }

        @JavascriptInterface
        public String getVersion() {
            return "1.4.0";
        }
    }

    private void applyImmersive(boolean on) {
        immersive = on;
        View decor = getWindow().getDecorView();
        if (on) {
            getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN);
            int flags = View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                    | View.SYSTEM_UI_FLAG_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN;
            decor.setSystemUiVisibility(flags);
        } else {
            getWindow().clearFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN);
            decor.setSystemUiVisibility(View.SYSTEM_UI_FLAG_VISIBLE);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus && immersive) applyImmersive(true);
    }

    @Override
    public void onBackPressed() {
        if (immersive) {
            // 返回键先退出课堂模式的沉浸式全屏
            if (web != null) {
                web.evaluateJavascript("(function(){try{if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen();}catch(e){}})();", null);
            }
            return;
        }
        if (web != null && web.canGoBack()) {
            web.goBack();
            return;
        }
        super.onBackPressed();
    }

    // ---------- 资源解压 ----------

    private File ensureExtracted() throws IOException {
        File base = new File(getFilesDir(), "www");
        File stamp = new File(getFilesDir(), "www.version");
        String want = String.valueOf(VERSION_CODE);
        File home = new File(base, HOME_FILE);
        if (stamp.exists() && home.exists() && want.equals(readSmall(stamp))) {
            baseDir = base;
            return base;
        }
        deleteRecursive(base);
        if (!base.mkdirs() && !base.isDirectory()) throw new IOException("无法创建应用数据目录");
        InputStream raw = getAssets().open(ASSET_ZIP);
        ZipInputStream zis = new ZipInputStream(new BufferedInputStream(raw));
        try {
            byte[] buf = new byte[16384];
            ZipEntry e;
            while ((e = zis.getNextEntry()) != null) {
                String name = e.getName().replace('\\', '/');
                if (name.startsWith("/") || name.contains("..")) { zis.closeEntry(); continue; }
                File out = new File(base, name);
                if (e.isDirectory()) { out.mkdirs(); zis.closeEntry(); continue; }
                File parent = out.getParentFile();
                if (parent != null && !parent.isDirectory() && !parent.mkdirs()) throw new IOException("mkdir failed: " + parent);
                OutputStream os = new BufferedOutputStream(new FileOutputStream(out));
                try {
                    int n;
                    while ((n = zis.read(buf)) > 0) os.write(buf, 0, n);
                } finally {
                    os.close();
                }
                zis.closeEntry();
            }
        } finally {
            try { zis.close(); } catch (IOException ignored) { }
        }
        if (!home.exists()) throw new IOException("资源包缺少 " + HOME_FILE);
        writeSmall(stamp, want);
        baseDir = base;
        return base;
    }

    private static String readSmall(File f) {
        try {
            java.io.FileInputStream in = new java.io.FileInputStream(f);
            try {
                byte[] b = new byte[32];
                int n = in.read(b);
                return n > 0 ? new String(b, 0, n, "UTF-8").trim() : "";
            } finally { in.close(); }
        } catch (IOException e) { return ""; }
    }

    private static void writeSmall(File f, String s) throws IOException {
        FileOutputStream out = new FileOutputStream(f);
        try { out.write(s.getBytes("UTF-8")); } finally { out.close(); }
    }

    private static void deleteRecursive(File f) {
        if (f == null || !f.exists()) return;
        File[] kids = f.listFiles();
        if (kids != null) {
            for (File k : kids) deleteRecursive(k);
        }
        f.delete();
    }

    // ---------- 生命周期 ----------

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        if (web != null) web.saveState(outState);
        super.onSaveInstanceState(outState);
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (web != null) web.onResume();
    }

    @Override
    protected void onPause() {
        if (web != null) web.onPause();
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        if (web != null) {
            web.destroy();
            web = null;
        }
        super.onDestroy();
    }
}