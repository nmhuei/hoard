package androidx.activity;

import android.os.Build;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;
import androidx.fragment.app.G;
import androidx.fragment.app.y;
import androidx.lifecycle.EnumC0089m;
import java.util.Iterator;
import java.util.ListIterator;

/* JADX INFO: loaded from: classes.dex */
public final class u {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Runnable f975a;
    public final M0.a b = new M0.a();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public y f976c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final OnBackInvokedCallback f977d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public OnBackInvokedDispatcher f978e;
    public boolean f;
    public boolean g;

    public u(Runnable runnable) {
        this.f975a = runnable;
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 33) {
            this.f977d = i2 >= 34 ? r.f967a.a(new m(this, 0), new m(this, 1), new n(this, 0), new n(this, 1)) : p.f963a.a(new n(this, 2));
        }
    }

    public final void a(androidx.lifecycle.r rVar, y yVar) {
        T0.c.e(yVar, "onBackPressedCallback");
        androidx.lifecycle.t tVarD = rVar.d();
        if (tVarD.f1478c == EnumC0089m.g) {
            return;
        }
        yVar.b.add(new OnBackPressedDispatcher$LifecycleOnBackPressedCancellable(this, tVarD, yVar));
        d();
        yVar.f1440c = new t(0, this);
    }

    public final void b() {
        Object objPrevious;
        M0.a aVar = this.b;
        aVar.getClass();
        ListIterator listIterator = aVar.listIterator(aVar.f503i);
        do {
            if (!listIterator.hasPrevious()) {
                objPrevious = null;
                break;
            }
            objPrevious = listIterator.previous();
        } while (!((y) objPrevious).f1439a);
        y yVar = (y) objPrevious;
        this.f976c = null;
        if (yVar == null) {
            this.f975a.run();
            return;
        }
        G g = yVar.f1441d;
        g.x(true);
        if (g.f1253h.f1439a) {
            g.K();
        } else {
            g.g.b();
        }
    }

    public final void c(boolean z2) {
        OnBackInvokedDispatcher onBackInvokedDispatcher = this.f978e;
        OnBackInvokedCallback onBackInvokedCallback = this.f977d;
        if (onBackInvokedDispatcher == null || onBackInvokedCallback == null) {
            return;
        }
        p pVar = p.f963a;
        if (z2 && !this.f) {
            pVar.b(onBackInvokedDispatcher, 0, onBackInvokedCallback);
            this.f = true;
        } else {
            if (z2 || !this.f) {
                return;
            }
            pVar.c(onBackInvokedDispatcher, onBackInvokedCallback);
            this.f = false;
        }
    }

    public final void d() {
        boolean z2 = this.g;
        boolean z3 = false;
        M0.a aVar = this.b;
        if (aVar == null || !aVar.isEmpty()) {
            Iterator<E> it = aVar.iterator();
            while (it.hasNext()) {
                if (((y) it.next()).f1439a) {
                    z3 = true;
                    break;
                }
            }
        }
        this.g = z3;
        if (z3 == z2 || Build.VERSION.SDK_INT < 33) {
            return;
        }
        c(z3);
    }
}
