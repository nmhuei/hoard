package p013j;

import C.g;
import android.content.Context;
import android.os.Build;
import android.util.Log;
import android.widget.PopupWindow;
import java.lang.reflect.Method;
import p011i.m;
import p011i.o;

/* JADX INFO: loaded from: classes.dex */
public final class K0 extends F0 implements G0 {

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public static final Method f2636D;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public g f2637C;

    static {
        try {
            if (Build.VERSION.SDK_INT <= 28) {
                f2636D = PopupWindow.class.getDeclaredMethod("setTouchModal", Boolean.TYPE);
            }
        } catch (NoSuchMethodException unused) {
            Log.i("MenuPopupWindow", "Could not find method setTouchModal() on PopupWindow. Oh well.");
        }
    }

    @Override // p013j.G0
    public final void j(m mVar, o oVar) {
        g gVar = this.f2637C;
        if (gVar != null) {
            gVar.j(mVar, oVar);
        }
    }

    @Override // p013j.G0
    public final void p(m mVar, o oVar) {
        g gVar = this.f2637C;
        if (gVar != null) {
            gVar.p(mVar, oVar);
        }
    }

    @Override // p013j.F0
    public final C0148s0 q(Context context, boolean z2) {
        J0 j2 = new J0(context, z2);
        j2.setHoverListener(this);
        return j2;
    }
}
