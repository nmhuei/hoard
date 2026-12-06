package K;

import android.view.View;
import android.view.Window;

/* JADX INFO: loaded from: classes.dex */
public final class i0 extends A.a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Window f457e;

    public i0(Window window, F0.e eVar) {
        this.f457e = window;
    }

    public final void A0(int i2) {
        View decorView = this.f457e.getDecorView();
        decorView.setSystemUiVisibility((~i2) & decorView.getSystemUiVisibility());
    }

    @Override // A.a
    public final void o0(boolean z2) {
        if (!z2) {
            A0(16);
            return;
        }
        Window window = this.f457e;
        window.clearFlags(134217728);
        window.addFlags(Integer.MIN_VALUE);
        View decorView = window.getDecorView();
        decorView.setSystemUiVisibility(16 | decorView.getSystemUiVisibility());
    }

    @Override // A.a
    public final void p0(boolean z2) {
        if (!z2) {
            A0(8192);
            return;
        }
        Window window = this.f457e;
        window.clearFlags(67108864);
        window.addFlags(Integer.MIN_VALUE);
        View decorView = window.getDecorView();
        decorView.setSystemUiVisibility(8192 | decorView.getSystemUiVisibility());
    }
}
