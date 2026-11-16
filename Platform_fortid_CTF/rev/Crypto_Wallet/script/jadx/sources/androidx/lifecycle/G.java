package androidx.lifecycle;

import android.view.View;
import com.fortid.cryptowallet.R;
import java.util.Iterator;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public abstract class G {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final K f1452a = new K();
    public static final K b = new K();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final K f1453c = new K();

    public static final void a(a0.g gVar) {
        a0.d dVar;
        String str;
        EnumC0089m enumC0089m = gVar.d().f1478c;
        if (enumC0089m != EnumC0089m.f1470h && enumC0089m != EnumC0089m.f1471i) {
            throw new IllegalArgumentException("Failed requirement.");
        }
        a0.e eVarB = gVar.b();
        eVarB.getClass();
        Iterator it = ((p017l.f) eVarB.f885d).iterator();
        do {
            p017l.b bVar = (p017l.b) it;
            if (!bVar.hasNext()) {
                dVar = null;
                break;
            }
            Map.Entry entry = (Map.Entry) bVar.next();
            T0.c.d(entry, "components");
            str = (String) entry.getKey();
            dVar = (a0.d) entry.getValue();
        } while (!T0.c.a(str, "androidx.lifecycle.internal.SavedStateHandlesProvider"));
        if (dVar == null) {
            H h2 = new H(gVar.b(), (M) gVar);
            gVar.b().e("androidx.lifecycle.internal.SavedStateHandlesProvider", h2);
            gVar.d().a(new SavedStateHandleAttacher(h2));
        }
    }

    public static final void b(View view, r rVar) {
        T0.c.e(view, "<this>");
        view.setTag(R.id.view_tree_lifecycle_owner, rVar);
    }
}
