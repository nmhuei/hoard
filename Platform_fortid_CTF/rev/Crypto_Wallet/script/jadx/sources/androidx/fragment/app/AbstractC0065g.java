package androidx.fragment.app;

import android.content.Context;
import android.content.IntentFilter;
import android.view.MenuItem;
import java.util.HashSet;

/* JADX INFO: renamed from: androidx.fragment.app.g, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractC0065g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public Object f1355a;
    public Object b;

    public AbstractC0065g(Context context) {
        this.f1355a = context;
    }

    public void c() {
        p006e.w wVar = (p006e.w) this.f1355a;
        if (wVar != null) {
            try {
                ((p006e.z) this.b).f2227k.unregisterReceiver(wVar);
            } catch (IllegalArgumentException unused) {
            }
            this.f1355a = null;
        }
    }

    public void d() {
        Q q2 = (Q) this.f1355a;
        HashSet hashSet = q2.f1314e;
        if (hashSet.remove((G.d) this.b) && hashSet.isEmpty()) {
            q2.b();
        }
    }

    public abstract IntentFilter e();

    public abstract int f();

    public MenuItem g(MenuItem menuItem) {
        if (!(menuItem instanceof E.a)) {
            return menuItem;
        }
        E.a aVar = (E.a) menuItem;
        if (((p023o.j) this.b) == null) {
            this.b = new p023o.j(0);
        }
        MenuItem menuItem2 = (MenuItem) ((p023o.j) this.b).get(aVar);
        if (menuItem2 != null) {
            return menuItem2;
        }
        p011i.t tVar = new p011i.t((Context) this.f1355a, aVar);
        ((p023o.j) this.b).put(aVar, tVar);
        return tVar;
    }

    public abstract void h();

    public void i() {
        c();
        IntentFilter intentFilterE = e();
        if (intentFilterE.countActions() == 0) {
            return;
        }
        if (((p006e.w) this.f1355a) == null) {
            this.f1355a = new p006e.w(this);
        }
        ((p006e.z) this.b).f2227k.registerReceiver((p006e.w) this.f1355a, intentFilterE);
    }

    public AbstractC0065g(Q q2, G.d dVar) {
        this.f1355a = q2;
        this.b = dVar;
    }

    public AbstractC0065g(p006e.z zVar) {
        this.b = zVar;
    }
}
