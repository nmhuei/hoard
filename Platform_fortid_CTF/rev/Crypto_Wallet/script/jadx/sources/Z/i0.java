package Z;

import android.view.View;
import androidx.recyclerview.widget.StaggeredGridLayoutManager;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/* JADX INFO: loaded from: classes.dex */
public class i0 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f770a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f771c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f772d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f773e;
    public final Object f;
    public final Object g;

    public i0(int i2) {
        this.f770a = 1;
        this.b = i2;
        if (i2 <= 0) {
            throw new IllegalArgumentException("maxSize <= 0");
        }
        this.f = new p025p.b();
        this.g = new F0.e(26);
    }

    public void a() {
        ArrayList arrayList = (ArrayList) this.f;
        View view = (View) arrayList.get(arrayList.size() - 1);
        f0 f0Var = (f0) view.getLayoutParams();
        this.f771c = ((StaggeredGridLayoutManager) this.g).f1592r.b(view);
        f0Var.getClass();
    }

    public void b() {
        ((ArrayList) this.f).clear();
        this.b = Integer.MIN_VALUE;
        this.f771c = Integer.MIN_VALUE;
        this.f772d = 0;
    }

    public int c() {
        boolean z2 = ((StaggeredGridLayoutManager) this.g).f1597w;
        ArrayList arrayList = (ArrayList) this.f;
        return z2 ? e(arrayList.size() - 1, -1) : e(0, arrayList.size());
    }

    public int d() {
        boolean z2 = ((StaggeredGridLayoutManager) this.g).f1597w;
        ArrayList arrayList = (ArrayList) this.f;
        return z2 ? e(0, arrayList.size()) : e(arrayList.size() - 1, -1);
    }

    public int e(int i2, int i3) {
        StaggeredGridLayoutManager staggeredGridLayoutManager = (StaggeredGridLayoutManager) this.g;
        int iK = staggeredGridLayoutManager.f1592r.k();
        int iG = staggeredGridLayoutManager.f1592r.g();
        int i4 = i3 > i2 ? 1 : -1;
        while (i2 != i3) {
            View view = (View) ((ArrayList) this.f).get(i2);
            int iE = staggeredGridLayoutManager.f1592r.e(view);
            int iB = staggeredGridLayoutManager.f1592r.b(view);
            boolean z2 = iE <= iG;
            boolean z3 = iB >= iK;
            if (z2 && z3 && (iE < iK || iB > iG)) {
                return L.H(view);
            }
            i2 += i4;
        }
        return -1;
    }

    public Object f(Object obj) {
        T0.c.e(obj, "key");
        synchronized (((F0.e) this.g)) {
            p025p.b bVar = (p025p.b) this.f;
            bVar.getClass();
            Object obj2 = ((LinkedHashMap) bVar.f2923a).get(obj);
            if (obj2 != null) {
                this.f772d++;
                return obj2;
            }
            this.f773e++;
            return null;
        }
    }

    public int g(int i2) {
        int i3 = this.f771c;
        if (i3 != Integer.MIN_VALUE) {
            return i3;
        }
        if (((ArrayList) this.f).size() == 0) {
            return i2;
        }
        a();
        return this.f771c;
    }

    public View h(int i2, int i3) {
        ArrayList arrayList = (ArrayList) this.f;
        StaggeredGridLayoutManager staggeredGridLayoutManager = (StaggeredGridLayoutManager) this.g;
        View view = null;
        if (i3 != -1) {
            int size = arrayList.size() - 1;
            while (size >= 0) {
                View view2 = (View) arrayList.get(size);
                if ((staggeredGridLayoutManager.f1597w && L.H(view2) >= i2) || ((!staggeredGridLayoutManager.f1597w && L.H(view2) <= i2) || !view2.hasFocusable())) {
                    break;
                }
                size--;
                view = view2;
            }
        } else {
            int size2 = arrayList.size();
            int i4 = 0;
            while (i4 < size2) {
                View view3 = (View) arrayList.get(i4);
                if ((staggeredGridLayoutManager.f1597w && L.H(view3) <= i2) || ((!staggeredGridLayoutManager.f1597w && L.H(view3) >= i2) || !view3.hasFocusable())) {
                    break;
                }
                i4++;
                view = view3;
            }
        }
        return view;
    }

    public int i(int i2) {
        int i3 = this.b;
        if (i3 != Integer.MIN_VALUE) {
            return i3;
        }
        if (((ArrayList) this.f).size() == 0) {
            return i2;
        }
        View view = (View) ((ArrayList) this.f).get(0);
        f0 f0Var = (f0) view.getLayoutParams();
        this.b = ((StaggeredGridLayoutManager) this.g).f1592r.e(view);
        f0Var.getClass();
        return this.b;
    }

    public Object j(Object obj, Object obj2) {
        Object objPut;
        T0.c.e(obj, "key");
        synchronized (((F0.e) this.g)) {
            this.f771c++;
            p025p.b bVar = (p025p.b) this.f;
            bVar.getClass();
            objPut = ((LinkedHashMap) bVar.f2923a).put(obj, obj2);
            if (objPut != null) {
                this.f771c--;
            }
        }
        int i2 = this.b;
        while (true) {
            synchronized (((F0.e) this.g)) {
                try {
                    if (this.f771c < 0 || (((LinkedHashMap) ((p025p.b) this.f).f2923a).isEmpty() && this.f771c != 0)) {
                        break;
                    }
                    if (this.f771c > i2 && !((LinkedHashMap) ((p025p.b) this.f).f2923a).isEmpty()) {
                        Set setEntrySet = ((LinkedHashMap) ((p025p.b) this.f).f2923a).entrySet();
                        T0.c.d(setEntrySet, "map.entries");
                        Object next = null;
                        if (setEntrySet instanceof List) {
                            List list = (List) setEntrySet;
                            if (!list.isEmpty()) {
                                next = list.get(0);
                            }
                        } else {
                            Iterator it = setEntrySet.iterator();
                            if (it.hasNext()) {
                                next = it.next();
                            }
                        }
                        Map.Entry entry = (Map.Entry) next;
                        if (entry != null) {
                            Object key = entry.getKey();
                            Object value = entry.getValue();
                            p025p.b bVar2 = (p025p.b) this.f;
                            bVar2.getClass();
                            T0.c.e(key, "key");
                            ((LinkedHashMap) bVar2.f2923a).remove(key);
                            int i3 = this.f771c;
                            T0.c.e(value, "value");
                            this.f771c = i3 - 1;
                        }
                    }
                    return objPut;
                } catch (Throwable th) {
                    throw th;
                }
            }
            return objPut;
        }
        throw new IllegalStateException("LruCache.sizeOf() is reporting inconsistent results!");
    }

    public String toString() {
        String str;
        switch (this.f770a) {
            case 1:
                synchronized (((F0.e) this.g)) {
                    try {
                        int i2 = this.f772d;
                        int i3 = this.f773e + i2;
                        str = "LruCache[maxSize=" + this.b + ",hits=" + this.f772d + ",misses=" + this.f773e + ",hitRate=" + (i3 != 0 ? (i2 * 100) / i3 : 0) + "%]";
                    } catch (Throwable th) {
                        throw th;
                    }
                }
                return str;
            default:
                return super.toString();
        }
    }

    public i0(StaggeredGridLayoutManager staggeredGridLayoutManager, int i2) {
        this.f770a = 0;
        this.g = staggeredGridLayoutManager;
        this.f = new ArrayList();
        this.b = Integer.MIN_VALUE;
        this.f771c = Integer.MIN_VALUE;
        this.f772d = 0;
        this.f773e = i2;
    }
}
