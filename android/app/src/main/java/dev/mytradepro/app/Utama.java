package dev.mytradepro.app;

import com.google.androidbrowserhelper.trusted.LauncherActivity;

/** Membuka aplikasi web, sekaligus menyegarkan widget yang terpasang. */
public class Utama extends LauncherActivity {
    @Override protected void onStart() { super.onStart(); Widget.segarkanSemua(this); }
}
