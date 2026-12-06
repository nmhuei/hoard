package K;

import android.view.View;
import android.view.Window;
import android.view.WindowInsetsController;

/* JADX INFO: loaded from: classes.dex */
public class j0 extends A.a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final WindowInsetsController f462e;
    public Window f;

    public j0(WindowInsetsController windowInsetsController, F0.e eVar) {
        this.f462e = windowInsetsController;
    }

    @Override // A.a
    public final void o0(boolean z2) {
        Window window = this.f;
        if (z2) {
            if (window != null) {
                View decorView = window.getDecorView();
                decorView.setSystemUiVisibility(decorView.getSystemUiVisibility() | 16);
            }
            this.f462e.setSystemBarsAppearance(16, 16);
            return;
        }
        if (window != null) {
            View decorView2 = window.getDecorView();
            decorView2.setSystemUiVisibility(decorView2.getSystemUiVisibility() & (-17));
        }
        this.f462e.setSystemBarsAppearance(0, 16);
    }

    @Override // A.a
    public final void p0(boolean z2) {
        Window window = this.f;
        if (z2) {
            if (window != null) {
                View decorView = window.getDecorView();
                decorView.setSystemUiVisibility(decorView.getSystemUiVisibility() | 8192);
            }
            this.f462e.setSystemBarsAppearance(8, 8);
            return;
        }
        if (window != null) {
            View decorView2 = window.getDecorView();
            decorView2.setSystemUiVisibility(decorView2.getSystemUiVisibility() & (-8193));
        }
        this.f462e.setSystemBarsAppearance(0, 8);
    }
}
