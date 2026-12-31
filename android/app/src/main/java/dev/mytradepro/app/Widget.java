package dev.mytradepro.app;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.view.View;
import android.widget.RemoteViews;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.regex.Pattern;

/** Dasar kedua widget. Data dari /api/widget sudah berupa teks siap tampil. Bila gagal, data terakhir tetap ditampilkan bersama jamnya. */
public abstract class Widget extends AppWidgetProvider {
    static final String SEGAR = "dev.mytradepro.app.SEGAR";
    private static final Pattern KODE = Pattern.compile("((ID|US):)?[A-Z][A-Z0-9-]{0,7}");

    protected abstract boolean lebar();

    static SharedPreferences simpan(Context c) { return c.getSharedPreferences("widget", Context.MODE_PRIVATE); }

    static String saring(String s) {
        StringBuilder o = new StringBuilder(); int n = 0;
        if (s != null) for (String x : s.toUpperCase(java.util.Locale.ROOT).split(",")) if (n < 6 && KODE.matcher(x.trim()).matches()) { if (n++ > 0) o.append(','); o.append(x.trim()); }
        return o.toString();
    }

    static void segarkanSemua(Context c) {
        for (Class<?> k : new Class<?>[]{WidgetKecil.class, WidgetLebar.class})
            if (AppWidgetManager.getInstance(c).getAppWidgetIds(new ComponentName(c, k)).length > 0) c.sendBroadcast(new Intent(c, k).setAction(SEGAR));
    }

    @Override public void onReceive(Context c, Intent i) {
        if (SEGAR.equals(i.getAction())) perbarui(c); else super.onReceive(c, i);
    }

    @Override public void onUpdate(Context c, AppWidgetManager m, int[] id) { perbarui(c); }

    private void perbarui(Context c) {
        final Context a = c.getApplicationContext(); final PendingResult p = goAsync();
        tampilkan(a, simpan(a).getString("json", null));
        new Thread(() -> {
            try {
                String t = ambil(BuildConfig.SITUS + "/api/widget?s=" + Uri.encode(simpan(a).getString("kode", "")));
                new JSONObject(t).getString("judul"); simpan(a).edit().putString("json", t).apply(); tampilkan(a, t);
            } catch (Exception e) { android.util.Log.w("Widget", "data tidak terambil, memakai yang terakhir", e); }
            finally { if (p != null) p.finish(); }
        }).start();
    }

    private void tampilkan(Context c, String json) { AppWidgetManager.getInstance(c).updateAppWidget(new ComponentName(c, getClass()), susun(c, json, lebar())); }

    private static String ambil(String u) throws Exception {
        HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(7000); h.setReadTimeout(7000);
        try (InputStream in = h.getInputStream()) {
            ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[4096]; int n; while ((n = in.read(b)) > 0 && o.size() < 65536) o.write(b, 0, n); return o.toString("UTF-8");
        } finally { h.disconnect(); }
    }

    /** Susunan tampilan; dipisah supaya bisa diuji tanpa HP. */
    static RemoteViews susun(Context c, String json, boolean lebar) {
        RemoteViews v = new RemoteViews(c.getPackageName(), lebar ? R.layout.widget_lebar : R.layout.widget_kecil);
        JSONObject j; try { j = new JSONObject(json == null ? "{}" : json); } catch (Exception e) { j = new JSONObject(); }
        v.setTextViewText(R.id.judul, j.optString("judul", "Memuat sinyal")); v.setTextViewText(R.id.ket, j.optString("ket", "Butuh koneksi internet")); v.setTextViewText(R.id.jam, j.optString("jam", ""));
        baris(c, v, R.id.sinyal, j.optJSONArray("sinyal"), lebar ? 3 : 2, true);
        if (lebar) {
            JSONArray s = j.optJSONArray("saham"); boolean ada = s != null && s.length() > 0;
            v.setTextViewText(R.id.judul2, ada ? "Pantauan" : "Pasar"); baris(c, v, R.id.saham, ada ? s : j.optJSONArray("pasar"), 4, false);
        }
        int f = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE;
        v.setOnClickPendingIntent(R.id.wadah, PendingIntent.getActivity(c, 0, new Intent(c, Utama.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), f));
        Class<?> k = lebar ? WidgetLebar.class : WidgetKecil.class;
        v.setOnClickPendingIntent(R.id.segar, PendingIntent.getBroadcast(c, 1, new Intent(c, k).setAction(SEGAR), f));
        return v;
    }

    private static void baris(Context c, RemoteViews v, int wadah, JSONArray a, int maks, boolean sinyal) {
        v.removeAllViews(wadah);
        for (int i = 0; a != null && i < Math.min(maks, a.length()); i++) {
            JSONObject x = a.optJSONObject(i); if (x == null) continue;
            RemoteViews b = new RemoteViews(c.getPackageName(), sinyal ? R.layout.baris_sinyal : R.layout.baris_saham); int w = x.optInt("w");
            b.setTextViewText(R.id.k, x.optString("k")); b.setTextViewText(R.id.v, x.optString("v")); b.setTextViewText(R.id.r, x.optString("r"));
            b.setViewVisibility(R.id.naik, w > 0 ? View.VISIBLE : View.GONE); b.setViewVisibility(R.id.turun, w < 0 ? View.VISIBLE : View.GONE); b.setViewVisibility(R.id.r, w == 0 ? View.VISIBLE : View.GONE);
            b.setTextViewText(R.id.naik, x.optString("r")); b.setTextViewText(R.id.turun, x.optString("r"));   // warna dari sumber daya, supaya ikut tema gelap HP
            v.addView(wadah, b);
        }
    }
}
