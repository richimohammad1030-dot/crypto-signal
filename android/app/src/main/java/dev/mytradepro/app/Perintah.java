package dev.mytradepro.app;

import android.app.Activity;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.net.Uri;
import android.os.Bundle;
import android.widget.Toast;

/** Perintah dari aplikasi web. Kode saham disaring, jadi halaman lain yang memanggilnya paling jauh hanya mengganti daftar di widget. */
public class Perintah extends Activity {
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        Uri u = getIntent() == null ? null : getIntent().getData();
        if (u != null && "pantauan".equals(u.getHost())) {
            Widget.simpan(this).edit().putString("kode", Widget.saring(u.getQueryParameter("s"))).apply();
            Widget.segarkanSemua(this);
            Toast.makeText(this, "Pantauan di widget sudah diperbarui", Toast.LENGTH_SHORT).show();
        } else if (u != null && "widget".equals(u.getHost())) {
            if ("1".equals(u.getQueryParameter("ada")) || u.getQueryParameter("s") != null) Widget.simpan(this).edit().putString("kode", Widget.saring(u.getQueryParameter("s"))).apply();
            AppWidgetManager m = AppWidgetManager.getInstance(this);
            Class<?> k = "kecil".equals(u.getQueryParameter("u")) ? WidgetKecil.class : WidgetLebar.class;
            if (!m.isRequestPinAppWidgetSupported() || !m.requestPinAppWidget(new ComponentName(this, k), null, null))
                Toast.makeText(this, "Tekan lama layar utama, pilih Widget, lalu cari MyTradePro", Toast.LENGTH_LONG).show();
        }
        finish();
    }
}
