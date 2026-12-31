package dev.mytradepro.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.view.View;
import android.widget.FrameLayout;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.RuntimeEnvironment;
import org.robolectric.annotation.Config;
import org.robolectric.annotation.GraphicsMode;

import java.io.File;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;

/** Menggambar kedua widget tanpa HP; gambarnya tersimpan di build/gambar untuk diperiksa. */
@RunWith(RobolectricTestRunner.class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(sdk = 34, qualifiers = "w411dp-h891dp-xxhdpi")
public class WidgetTest {
    private String baca(String f) throws Exception { return new String(getClass().getResourceAsStream("/" + f).readAllBytes(), StandardCharsets.UTF_8); }

    private void gambar(String nama, String json, boolean lebar, int w, int h) throws Exception {
        Context c = RuntimeEnvironment.getApplication(); float d = c.getResources().getDisplayMetrics().density; int W = Math.round(w * d), H = Math.round(h * d);
        FrameLayout f = new FrameLayout(c); View v = Widget.susun(c, json, lebar, h).apply(c, f); f.addView(v, new FrameLayout.LayoutParams(-1, -1));
        f.measure(View.MeasureSpec.makeMeasureSpec(W, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(H, View.MeasureSpec.EXACTLY)); f.layout(0, 0, W, H);
        Bitmap b = Bitmap.createBitmap(W, H, Bitmap.Config.ARGB_8888); f.draw(new Canvas(b)); File o = new File("build/gambar"); o.mkdirs();
        try (FileOutputStream s = new FileOutputStream(new File(o, nama + ".png"))) { b.compress(Bitmap.CompressFormat.PNG, 100, s); } assertTrue(W > 0);
    }

    private void semua(String t) throws Exception {
        String pantau = baca("pantauan.json"), pasar = baca("pasar.json");
        gambar("kecil-" + t, pasar, false, 165, 165); gambar("kecil-rendah-" + t, pasar, false, 150, 120); gambar("lebar-pasar-" + t, pasar, true, 345, 165); gambar("lebar-pantauan-" + t, pantau, true, 345, 165); gambar("lebar-rendah-" + t, pantau, true, 300, 120); gambar("lebar-tinggi-" + t, pantau, true, 345, 260); gambar("kosong-" + t, null, true, 345, 165);
    }

    @Test public void terang() throws Exception { semua("terang"); }

    @Test @Config(qualifiers = "w411dp-h891dp-night-xxhdpi") public void gelap() throws Exception { semua("gelap"); }

    @Test public void kodeDisaring() {
        assertEquals("BBCA,US:AAPL", Widget.saring("bbca, us:aapl,<script>,;drop,TERLALUPANJANG"));
        assertEquals("", Widget.saring(null)); assertEquals(6, Widget.saring("A,B,C,D,E,F,G,H").split(",").length);
    }
}
