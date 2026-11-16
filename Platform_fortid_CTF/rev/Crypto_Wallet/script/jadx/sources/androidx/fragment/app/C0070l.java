package androidx.fragment.app;

import android.app.Dialog;
import android.view.View;

/* JADX INFO: renamed from: androidx.fragment.app.l, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0070l extends P.e {
    public final /* synthetic */ C0073o g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ DialogInterfaceOnCancelListenerC0071m f1362h;

    public C0070l(DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m, C0073o c0073o) {
        this.f1362h = dialogInterfaceOnCancelListenerC0071m;
        this.g = c0073o;
    }

    @Override // P.e
    public final View G(int i2) {
        C0073o c0073o = this.g;
        if (c0073o.H()) {
            return c0073o.G(i2);
        }
        Dialog dialog = this.f1362h.f1372c0;
        if (dialog != null) {
            return dialog.findViewById(i2);
        }
        return null;
    }

    @Override // P.e
    public final boolean H() {
        return this.g.H() || this.f1362h.f1375f0;
    }
}
