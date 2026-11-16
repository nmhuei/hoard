package androidx.lifecycle;

import android.os.Bundle;
import java.util.Iterator;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public final class H implements a0.d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final a0.e f1454a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Bundle f1455c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final L0.c f1456d;

    public H(a0.e eVar, M m2) {
        T0.c.e(eVar, "savedStateRegistry");
        this.f1454a = eVar;
        this.f1456d = new L0.c(new M0.j(1, m2));
    }

    @Override // a0.d
    public final Bundle a() {
        Bundle bundle = new Bundle();
        Bundle bundle2 = this.f1455c;
        if (bundle2 != null) {
            bundle.putAll(bundle2);
        }
        Iterator it = ((I) this.f1456d.a()).f1457c.entrySet().iterator();
        if (!it.hasNext()) {
            this.b = false;
            return bundle;
        }
        Map.Entry entry = (Map.Entry) it.next();
        entry.getValue().getClass();
        throw new ClassCastException();
    }
}
