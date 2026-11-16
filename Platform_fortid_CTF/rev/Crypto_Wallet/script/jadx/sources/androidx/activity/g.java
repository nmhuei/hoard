package androidx.activity;

import android.content.Intent;
import android.os.Bundle;
import androidx.fragment.app.x;
import java.util.ArrayList;
import java.util.HashMap;

/* JADX INFO: loaded from: classes.dex */
public final class g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final HashMap f936a = new HashMap();
    public final HashMap b = new HashMap();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final HashMap f937c = new HashMap();

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ArrayList f938d = new ArrayList();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final transient HashMap f939e = new HashMap();
    public final HashMap f = new HashMap();
    public final Bundle g = new Bundle();

    public final boolean a(int i2, int i3, Intent intent) {
        String str = (String) this.f936a.get(Integer.valueOf(i2));
        if (str == null) {
            return false;
        }
        androidx.activity.result.b bVar = (androidx.activity.result.b) this.f939e.get(str);
        if (bVar != null) {
            x xVar = bVar.f969a;
            if (this.f938d.contains(str)) {
                xVar.a(bVar.b.N(i3, intent));
                this.f938d.remove(str);
                return true;
            }
        }
        this.f.remove(str);
        this.g.putParcelable(str, new androidx.activity.result.a(i3, intent));
        return true;
    }

    public final B.i b(String str, P.e eVar, x xVar) {
        int i2;
        HashMap map;
        HashMap map2 = this.b;
        if (((Integer) map2.get(str)) == null) {
            U0.e.g.getClass();
            int iNextInt = U0.e.f608h.a().nextInt(2147418112);
            while (true) {
                i2 = iNextInt + 65536;
                map = this.f936a;
                if (!map.containsKey(Integer.valueOf(i2))) {
                    break;
                }
                U0.e.g.getClass();
                iNextInt = U0.e.f608h.a().nextInt(2147418112);
            }
            map.put(Integer.valueOf(i2), str);
            map2.put(str, Integer.valueOf(i2));
        }
        this.f939e.put(str, new androidx.activity.result.b(xVar, eVar));
        HashMap map3 = this.f;
        if (map3.containsKey(str)) {
            Object obj = map3.get(str);
            map3.remove(str);
            xVar.a(obj);
        }
        Bundle bundle = this.g;
        androidx.activity.result.a aVar = (androidx.activity.result.a) bundle.getParcelable(str);
        if (aVar != null) {
            bundle.remove(str);
            xVar.a(eVar.N(aVar.g, aVar.f968h));
        }
        return new B.i(this, str, 9, false);
    }
}
