package androidx.activity;

import android.os.Bundle;
import androidx.fragment.app.C0076s;
import androidx.fragment.app.G;
import androidx.lifecycle.EnumC0088l;
import java.util.ArrayList;
import java.util.HashMap;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class e implements a0.d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f934a;
    public final /* synthetic */ Object b;

    public /* synthetic */ e(int i2, Object obj) {
        this.f934a = i2;
        this.b = obj;
    }

    @Override // a0.d
    public final Bundle a() {
        switch (this.f934a) {
            case 0:
                AbstractActivityC0104h abstractActivityC0104h = (AbstractActivityC0104h) this.b;
                Bundle bundle = new Bundle();
                g gVar = abstractActivityC0104h.f950j;
                gVar.getClass();
                HashMap map = gVar.b;
                bundle.putIntegerArrayList("KEY_COMPONENT_ACTIVITY_REGISTERED_RCS", new ArrayList<>(map.values()));
                bundle.putStringArrayList("KEY_COMPONENT_ACTIVITY_REGISTERED_KEYS", new ArrayList<>(map.keySet()));
                bundle.putStringArrayList("KEY_COMPONENT_ACTIVITY_LAUNCHED_KEYS", new ArrayList<>(gVar.f938d));
                bundle.putBundle("KEY_COMPONENT_ACTIVITY_PENDING_RESULT", (Bundle) gVar.g.clone());
                return bundle;
            case 1:
                AbstractActivityC0104h abstractActivityC0104h2 = (AbstractActivityC0104h) this.b;
                while (AbstractActivityC0104h.n(((C0076s) abstractActivityC0104h2.f2152r.b).f1429j)) {
                }
                abstractActivityC0104h2.f2153s.d(EnumC0088l.ON_STOP);
                return new Bundle();
            default:
                return ((G) this.b).Q();
        }
    }
}
