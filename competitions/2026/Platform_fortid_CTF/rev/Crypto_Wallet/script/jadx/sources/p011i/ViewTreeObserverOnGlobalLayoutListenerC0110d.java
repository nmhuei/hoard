package p011i;

import android.view.View;
import android.view.ViewTreeObserver;
import java.util.ArrayList;
import java.util.Iterator;
import p013j.K0;
import p013j.N;
import p013j.Q;

/* JADX INFO: renamed from: i.d, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class ViewTreeObserverOnGlobalLayoutListenerC0110d implements ViewTreeObserver.OnGlobalLayoutListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2471a;
    public final /* synthetic */ Object b;

    public /* synthetic */ ViewTreeObserverOnGlobalLayoutListenerC0110d(int i2, Object obj) {
        this.f2471a = i2;
        this.b = obj;
    }

    @Override // android.view.ViewTreeObserver.OnGlobalLayoutListener
    public final void onGlobalLayout() {
        switch (this.f2471a) {
            case 0:
                g gVar = (g) this.b;
                if (gVar.b()) {
                    ArrayList arrayList = gVar.f2480h;
                    if (arrayList.size() > 0 && !((f) arrayList.get(0)).f2475a.f2620y) {
                        View view = gVar.f2487o;
                        if (view != null && view.isShown()) {
                            Iterator it = arrayList.iterator();
                            while (it.hasNext()) {
                                ((f) it.next()).f2475a.h();
                            }
                        } else {
                            gVar.dismiss();
                        }
                        break;
                    }
                }
                break;
            case 1:
                D d2 = (D) this.b;
                if (d2.b()) {
                    K0 k2 = d2.f2441h;
                    if (!k2.f2620y) {
                        View view2 = d2.f2446m;
                        if (view2 != null && view2.isShown()) {
                            k2.h();
                        } else {
                            d2.dismiss();
                        }
                    }
                }
                break;
            case 2:
                Q q2 = (Q) this.b;
                if (!q2.getInternalPopup().b()) {
                    q2.f.f(q2.getTextDirection(), q2.getTextAlignment());
                }
                ViewTreeObserver viewTreeObserver = q2.getViewTreeObserver();
                if (viewTreeObserver != null) {
                    viewTreeObserver.removeOnGlobalLayoutListener(this);
                }
                break;
            default:
                N n2 = (N) this.b;
                Q q3 = n2.f2648G;
                n2.getClass();
                if (q3.isAttachedToWindow() && q3.getGlobalVisibleRect(n2.f2647E)) {
                    n2.s();
                    n2.h();
                } else {
                    n2.dismiss();
                }
                break;
        }
    }
}
