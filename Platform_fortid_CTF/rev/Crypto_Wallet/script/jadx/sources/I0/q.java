package I0;

import K.AbstractC0033z;
import K.J;
import android.view.View;
import android.view.ViewTreeObserver;
import android.view.accessibility.AccessibilityManager;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class q implements View.OnAttachStateChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f328a;
    public final /* synthetic */ Object b;

    public /* synthetic */ q(int i2, Object obj) {
        this.f328a = i2;
        this.b = obj;
    }

    private final void a(View view) {
    }

    private final void b(View view) {
    }

    private final void c(View view) {
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewAttachedToWindow(View view) {
        AccessibilityManager accessibilityManager;
        Object obj = this.b;
        switch (this.f328a) {
            case 0:
                s sVar = (s) obj;
                if (sVar.f349u != null && (accessibilityManager = sVar.f348t) != null) {
                    WeakHashMap weakHashMap = J.f401a;
                    if (sVar.isAttachedToWindow()) {
                        accessibilityManager.addTouchExplorationStateChangeListener(new L.b(sVar.f349u));
                    }
                    break;
                }
                break;
            case 1:
                View view2 = (View) obj;
                view2.removeOnAttachStateChangeListener(this);
                WeakHashMap weakHashMap2 = J.f401a;
                AbstractC0033z.c(view2);
                break;
        }
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewDetachedFromWindow(View view) {
        AccessibilityManager accessibilityManager;
        switch (this.f328a) {
            case 0:
                s sVar = (s) this.b;
                l lVar = sVar.f349u;
                if (lVar != null && (accessibilityManager = sVar.f348t) != null) {
                    accessibilityManager.removeTouchExplorationStateChangeListener(new L.b(lVar));
                    break;
                }
                break;
            case 1:
                break;
            case 2:
                p011i.g gVar = (p011i.g) this.b;
                ViewTreeObserver viewTreeObserver = gVar.f2496x;
                if (viewTreeObserver != null) {
                    if (!viewTreeObserver.isAlive()) {
                        gVar.f2496x = view.getViewTreeObserver();
                    }
                    gVar.f2496x.removeGlobalOnLayoutListener(gVar.f2481i);
                }
                view.removeOnAttachStateChangeListener(this);
                break;
            default:
                p011i.D d2 = (p011i.D) this.b;
                ViewTreeObserver viewTreeObserver2 = d2.f2448o;
                if (viewTreeObserver2 != null) {
                    if (!viewTreeObserver2.isAlive()) {
                        d2.f2448o = view.getViewTreeObserver();
                    }
                    d2.f2448o.removeGlobalOnLayoutListener(d2.f2442i);
                }
                view.removeOnAttachStateChangeListener(this);
                break;
        }
    }
}
