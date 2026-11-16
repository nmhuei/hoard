package p006e;

import A.a;
import B.i;
import K.AbstractC0033z;
import K.J;
import android.view.View;
import android.view.ViewGroup;
import android.widget.PopupWindow;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class q extends a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f2169e;
    public final /* synthetic */ Object f;

    public /* synthetic */ q(int i2, Object obj) {
        this.f2169e = i2;
        this.f = obj;
    }

    @Override // K.L
    public final void a() {
        Object obj = this.f;
        switch (this.f2169e) {
            case 0:
                o oVar = (o) obj;
                oVar.b.f2238v.setAlpha(1.0f);
                z zVar = oVar.b;
                zVar.f2241y.d(null);
                zVar.f2241y = null;
                break;
            case 1:
                z zVar2 = (z) obj;
                zVar2.f2238v.setAlpha(1.0f);
                zVar2.f2241y.d(null);
                zVar2.f2241y = null;
                break;
            default:
                i iVar = (i) obj;
                ((z) iVar.f24c).f2238v.setVisibility(8);
                z zVar3 = (z) iVar.f24c;
                PopupWindow popupWindow = zVar3.f2239w;
                if (popupWindow != null) {
                    popupWindow.dismiss();
                } else if (zVar3.f2238v.getParent() instanceof View) {
                    View view = (View) zVar3.f2238v.getParent();
                    WeakHashMap weakHashMap = J.f401a;
                    AbstractC0033z.c(view);
                }
                zVar3.f2238v.e();
                zVar3.f2241y.d(null);
                zVar3.f2241y = null;
                ViewGroup viewGroup = zVar3.f2195A;
                WeakHashMap weakHashMap2 = J.f401a;
                AbstractC0033z.c(viewGroup);
                break;
        }
    }

    @Override // A.a, K.L
    public void c() {
        Object obj = this.f;
        switch (this.f2169e) {
            case 0:
                ((o) obj).b.f2238v.setVisibility(0);
                break;
            case 1:
                z zVar = (z) obj;
                zVar.f2238v.setVisibility(0);
                if (zVar.f2238v.getParent() instanceof View) {
                    View view = (View) zVar.f2238v.getParent();
                    WeakHashMap weakHashMap = J.f401a;
                    AbstractC0033z.c(view);
                }
                break;
        }
    }
}
