package androidx.lifecycle;

import android.os.Looper;
import android.util.Log;
import android.view.View;
import androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public class x {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final Object f1486j = new Object();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object f1487a;
    public final p017l.f b = new p017l.f();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f1488c = 0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1489d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public volatile Object f1490e;
    public volatile Object f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f1491h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f1492i;

    public x() {
        Object obj = f1486j;
        this.f = obj;
        this.f1490e = obj;
        this.g = -1;
    }

    public static void a(String str) {
        ((p015k.a) p015k.a.k().f2832a).getClass();
        if (Looper.getMainLooper().getThread() == Thread.currentThread()) {
            return;
        }
        throw new IllegalStateException("Cannot invoke " + str + " on a background thread");
    }

    public final void b(w wVar) {
        if (wVar.b) {
            if (!wVar.e()) {
                wVar.c(false);
                return;
            }
            int i2 = wVar.f1484c;
            int i3 = this.g;
            if (i2 >= i3) {
                return;
            }
            wVar.f1484c = i3;
            C.g gVar = wVar.f1483a;
            Object obj = this.f1490e;
            gVar.getClass();
            if (((r) obj) != null) {
                DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m = (DialogInterfaceOnCancelListenerC0071m) gVar.b;
                if (dialogInterfaceOnCancelListenerC0071m.f1368Y) {
                    View viewD = dialogInterfaceOnCancelListenerC0071m.D();
                    if (viewD.getParent() != null) {
                        throw new IllegalStateException("DialogFragment can not be attached to a container view");
                    }
                    if (dialogInterfaceOnCancelListenerC0071m.f1372c0 != null) {
                        if (Log.isLoggable("FragmentManager", 3)) {
                            Log.d("FragmentManager", "DialogFragment " + gVar + " setting the content view on " + dialogInterfaceOnCancelListenerC0071m.f1372c0);
                        }
                        dialogInterfaceOnCancelListenerC0071m.f1372c0.setContentView(viewD);
                    }
                }
            }
        }
    }

    public final void c(w wVar) {
        if (this.f1491h) {
            this.f1492i = true;
            return;
        }
        this.f1491h = true;
        do {
            this.f1492i = false;
            if (wVar != null) {
                b(wVar);
                wVar = null;
            } else {
                p017l.f fVar = this.b;
                fVar.getClass();
                p017l.d dVar = new p017l.d(fVar);
                fVar.f2872i.put(dVar, Boolean.FALSE);
                while (dVar.hasNext()) {
                    b((w) ((Map.Entry) dVar.next()).getValue());
                    if (this.f1492i) {
                        break;
                    }
                }
            }
        } while (this.f1492i);
        this.f1491h = false;
    }

    public final void d(C.g gVar) {
        Object obj;
        a("observeForever");
        v vVar = new v(this, gVar);
        p017l.f fVar = this.b;
        p017l.c cVarA = fVar.a(gVar);
        if (cVarA != null) {
            obj = cVarA.b;
        } else {
            p017l.c cVar = new p017l.c(gVar, vVar);
            fVar.f2873j++;
            p017l.c cVar2 = fVar.f2871h;
            if (cVar2 == null) {
                fVar.g = cVar;
                fVar.f2871h = cVar;
            } else {
                cVar2.f2867c = cVar;
                cVar.f2868d = cVar2;
                fVar.f2871h = cVar;
            }
            obj = null;
        }
        w wVar = (w) obj;
        if (wVar instanceof LiveData$LifecycleBoundObserver) {
            throw new IllegalArgumentException("Cannot add the same observer with different lifecycles");
        }
        if (wVar != null) {
            return;
        }
        vVar.c(true);
    }
}
