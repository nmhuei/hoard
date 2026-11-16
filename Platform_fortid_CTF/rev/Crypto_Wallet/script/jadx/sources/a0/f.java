package a0;

import android.os.Bundle;
import androidx.activity.j;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.EnumC0089m;
import androidx.lifecycle.p;
import androidx.lifecycle.r;
import androidx.lifecycle.t;
import androidx.savedstate.Recreator;
import java.util.ArrayList;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f887a;
    public final Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Object f888c;

    public f(g gVar) {
        this.b = gVar;
        this.f888c = new e();
    }

    public void a() {
        g gVar = (g) this.b;
        t tVarD = gVar.d();
        if (tVarD.f1478c != EnumC0089m.f1470h) {
            throw new IllegalStateException("Restarter must be created only during owner's initialization stage");
        }
        tVarD.a(new Recreator(gVar));
        final e eVar = (e) this.f888c;
        eVar.getClass();
        if (eVar.f883a) {
            throw new IllegalStateException("SavedStateRegistry was already attached.");
        }
        tVarD.a(new p() { // from class: a0.b
            @Override // androidx.lifecycle.p
            public final void b(r rVar, EnumC0088l enumC0088l) {
                e eVar2 = eVar;
                T0.c.e(eVar2, "this$0");
                if (enumC0088l == EnumC0088l.ON_START) {
                    eVar2.f884c = true;
                } else if (enumC0088l == EnumC0088l.ON_STOP) {
                    eVar2.f884c = false;
                }
            }
        });
        eVar.f883a = true;
        this.f887a = true;
    }

    public void b(Bundle bundle) {
        if (!this.f887a) {
            a();
        }
        t tVarD = ((g) this.b).d();
        if (tVarD.f1478c.compareTo(EnumC0089m.f1472j) >= 0) {
            throw new IllegalStateException(("performRestore cannot be called when owner is " + tVarD.f1478c).toString());
        }
        e eVar = (e) this.f888c;
        if (!eVar.f883a) {
            throw new IllegalStateException("You must call performAttach() before calling performRestore(Bundle).");
        }
        if (eVar.b) {
            throw new IllegalStateException("SavedStateRegistry was already restored.");
        }
        eVar.f886e = bundle != null ? bundle.getBundle("androidx.lifecycle.BundlableSavedStateRegistry.key") : null;
        eVar.b = true;
    }

    public void c(Bundle bundle) {
        T0.c.e(bundle, "outBundle");
        e eVar = (e) this.f888c;
        eVar.getClass();
        Bundle bundle2 = new Bundle();
        Bundle bundle3 = (Bundle) eVar.f886e;
        if (bundle3 != null) {
            bundle2.putAll(bundle3);
        }
        p017l.f fVar = (p017l.f) eVar.f885d;
        fVar.getClass();
        p017l.d dVar = new p017l.d(fVar);
        fVar.f2872i.put(dVar, Boolean.FALSE);
        while (dVar.hasNext()) {
            Map.Entry entry = (Map.Entry) dVar.next();
            bundle2.putBundle((String) entry.getKey(), ((d) entry.getValue()).a());
        }
        if (bundle2.isEmpty()) {
            return;
        }
        bundle.putBundle("androidx.lifecycle.BundlableSavedStateRegistry.key", bundle2);
    }

    public f(j jVar, androidx.activity.d dVar) {
        this.b = new Object();
        this.f888c = new ArrayList();
    }
}
