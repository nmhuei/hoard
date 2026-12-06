package androidx.fragment.app;

import K.C0018j;
import android.os.Bundle;
import android.os.Looper;
import android.os.Parcelable;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import androidx.lifecycle.EnumC0089m;
import com.fortid.cryptowallet.R;
import java.io.FileDescriptor;
import java.io.PrintWriter;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.atomic.AtomicInteger;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final class G {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public B.i f1237A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public B.i f1238B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public ArrayDeque f1239C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public boolean f1240D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public boolean f1241E;
    public boolean F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public boolean f1242G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public boolean f1243H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public ArrayList f1244I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public ArrayList f1245J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public ArrayList f1246K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public I f1247L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public final I0.E f1248M;
    public boolean b;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ArrayList f1251d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public ArrayList f1252e;
    public androidx.activity.u g;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final B.i f1257l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final CopyOnWriteArrayList f1258m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final w f1259n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final w f1260o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final w f1261p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final w f1262q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final z f1263r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int f1264s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public C0076s f1265t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public P.e f1266u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public AbstractComponentCallbacksC0075q f1267v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public AbstractComponentCallbacksC0075q f1268w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final A f1269x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final F0.e f1270y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public B.i f1271z;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ArrayList f1249a = new ArrayList();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final H0.n f1250c = new H0.n(3);
    public final v f = new v(this);

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final y f1253h = new y(this);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final AtomicInteger f1254i = new AtomicInteger();

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Map f1255j = Collections.synchronizedMap(new HashMap());

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final Map f1256k = Collections.synchronizedMap(new HashMap());

    /* JADX WARN: Type inference failed for: r0v12, types: [androidx.fragment.app.w] */
    /* JADX WARN: Type inference failed for: r0v13, types: [androidx.fragment.app.w] */
    /* JADX WARN: Type inference failed for: r0v14, types: [androidx.fragment.app.w] */
    /* JADX WARN: Type inference failed for: r0v15, types: [androidx.fragment.app.w] */
    public G() {
        Collections.synchronizedMap(new HashMap());
        this.f1257l = new B.i(this);
        this.f1258m = new CopyOnWriteArrayList();
        final int i2 = 0;
        this.f1259n = new J.a(this) { // from class: androidx.fragment.app.w
            public final /* synthetic */ G b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i2) {
                    case 0:
                        G g = this.b;
                        if (g.F()) {
                            g.h(false);
                        }
                        break;
                    case 1:
                        Integer num = (Integer) obj;
                        G g2 = this.b;
                        if (g2.F() && num.intValue() == 80) {
                            g2.l(false);
                            break;
                        }
                        break;
                    case 2:
                        p043z.e eVar = (p043z.e) obj;
                        G g3 = this.b;
                        if (g3.F()) {
                            g3.m(eVar.f3501a, false);
                        }
                        break;
                    default:
                        p043z.f fVar = (p043z.f) obj;
                        G g4 = this.b;
                        if (g4.F()) {
                            g4.r(fVar.f3502a, false);
                        }
                        break;
                }
            }
        };
        final int i3 = 1;
        this.f1260o = new J.a(this) { // from class: androidx.fragment.app.w
            public final /* synthetic */ G b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i3) {
                    case 0:
                        G g = this.b;
                        if (g.F()) {
                            g.h(false);
                        }
                        break;
                    case 1:
                        Integer num = (Integer) obj;
                        G g2 = this.b;
                        if (g2.F() && num.intValue() == 80) {
                            g2.l(false);
                            break;
                        }
                        break;
                    case 2:
                        p043z.e eVar = (p043z.e) obj;
                        G g3 = this.b;
                        if (g3.F()) {
                            g3.m(eVar.f3501a, false);
                        }
                        break;
                    default:
                        p043z.f fVar = (p043z.f) obj;
                        G g4 = this.b;
                        if (g4.F()) {
                            g4.r(fVar.f3502a, false);
                        }
                        break;
                }
            }
        };
        final int i4 = 2;
        this.f1261p = new J.a(this) { // from class: androidx.fragment.app.w
            public final /* synthetic */ G b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i4) {
                    case 0:
                        G g = this.b;
                        if (g.F()) {
                            g.h(false);
                        }
                        break;
                    case 1:
                        Integer num = (Integer) obj;
                        G g2 = this.b;
                        if (g2.F() && num.intValue() == 80) {
                            g2.l(false);
                            break;
                        }
                        break;
                    case 2:
                        p043z.e eVar = (p043z.e) obj;
                        G g3 = this.b;
                        if (g3.F()) {
                            g3.m(eVar.f3501a, false);
                        }
                        break;
                    default:
                        p043z.f fVar = (p043z.f) obj;
                        G g4 = this.b;
                        if (g4.F()) {
                            g4.r(fVar.f3502a, false);
                        }
                        break;
                }
            }
        };
        final int i5 = 3;
        this.f1262q = new J.a(this) { // from class: androidx.fragment.app.w
            public final /* synthetic */ G b;

            {
                this.b = this;
            }

            @Override // J.a
            public final void a(Object obj) {
                switch (i5) {
                    case 0:
                        G g = this.b;
                        if (g.F()) {
                            g.h(false);
                        }
                        break;
                    case 1:
                        Integer num = (Integer) obj;
                        G g2 = this.b;
                        if (g2.F() && num.intValue() == 80) {
                            g2.l(false);
                            break;
                        }
                        break;
                    case 2:
                        p043z.e eVar = (p043z.e) obj;
                        G g3 = this.b;
                        if (g3.F()) {
                            g3.m(eVar.f3501a, false);
                        }
                        break;
                    default:
                        p043z.f fVar = (p043z.f) obj;
                        G g4 = this.b;
                        if (g4.F()) {
                            g4.r(fVar.f3502a, false);
                        }
                        break;
                }
            }
        };
        this.f1263r = new z(this);
        this.f1264s = -1;
        this.f1269x = new A(this);
        this.f1270y = new F0.e(19);
        this.f1239C = new ArrayDeque();
        this.f1248M = new I0.E(9, this);
    }

    public static boolean E(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        abstractComponentCallbacksC0075q.getClass();
        boolean zE = false;
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 : abstractComponentCallbacksC0075q.f1419t.f1250c.h()) {
            if (abstractComponentCallbacksC0075q2 != null) {
                zE = E(abstractComponentCallbacksC0075q2);
            }
            if (zE) {
                return true;
            }
        }
        return false;
    }

    public static boolean G(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (abstractComponentCallbacksC0075q == null) {
            return true;
        }
        return abstractComponentCallbacksC0075q.f1387B && (abstractComponentCallbacksC0075q.f1417r == null || G(abstractComponentCallbacksC0075q.f1420u));
    }

    public static boolean H(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (abstractComponentCallbacksC0075q == null) {
            return true;
        }
        G g = abstractComponentCallbacksC0075q.f1417r;
        return abstractComponentCallbacksC0075q.equals(g.f1268w) && H(g.f1267v);
    }

    public static void W(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "show: " + abstractComponentCallbacksC0075q);
        }
        if (abstractComponentCallbacksC0075q.f1424y) {
            abstractComponentCallbacksC0075q.f1424y = false;
            abstractComponentCallbacksC0075q.f1393I = !abstractComponentCallbacksC0075q.f1393I;
        }
    }

    public final ViewGroup A(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        if (viewGroup != null) {
            return viewGroup;
        }
        if (abstractComponentCallbacksC0075q.f1422w > 0 && this.f1266u.H()) {
            View viewG = this.f1266u.G(abstractComponentCallbacksC0075q.f1422w);
            if (viewG instanceof ViewGroup) {
                return (ViewGroup) viewG;
            }
        }
        return null;
    }

    public final A B() {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1267v;
        return abstractComponentCallbacksC0075q != null ? abstractComponentCallbacksC0075q.f1417r.B() : this.f1269x;
    }

    public final F0.e C() {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1267v;
        return abstractComponentCallbacksC0075q != null ? abstractComponentCallbacksC0075q.f1417r.C() : this.f1270y;
    }

    public final void D(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "hide: " + abstractComponentCallbacksC0075q);
        }
        if (abstractComponentCallbacksC0075q.f1424y) {
            return;
        }
        abstractComponentCallbacksC0075q.f1424y = true;
        abstractComponentCallbacksC0075q.f1393I = true ^ abstractComponentCallbacksC0075q.f1393I;
        V(abstractComponentCallbacksC0075q);
    }

    public final boolean F() {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1267v;
        if (abstractComponentCallbacksC0075q == null) {
            return true;
        }
        return abstractComponentCallbacksC0075q.m() && this.f1267v.j().F();
    }

    public final void I(int i2, boolean z2) {
        HashMap map;
        C0076s c0076s;
        if (this.f1265t == null && i2 != -1) {
            throw new IllegalStateException("No activity");
        }
        if (z2 || i2 != this.f1264s) {
            this.f1264s = i2;
            H0.n nVar = this.f1250c;
            Iterator it = ((ArrayList) nVar.f260a).iterator();
            while (true) {
                boolean zHasNext = it.hasNext();
                map = (HashMap) nVar.b;
                if (!zHasNext) {
                    break;
                }
                L l2 = (L) map.get(((AbstractComponentCallbacksC0075q) it.next()).f1406e);
                if (l2 != null) {
                    l2.k();
                }
            }
            for (L l3 : map.values()) {
                if (l3 != null) {
                    l3.k();
                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l3.f1296c;
                    if (abstractComponentCallbacksC0075q.f1411l && !abstractComponentCallbacksC0075q.o()) {
                        nVar.m(l3);
                    }
                }
            }
            X();
            if (this.f1240D && (c0076s = this.f1265t) != null && this.f1264s == 7) {
                c0076s.f1430k.invalidateOptionsMenu();
                this.f1240D = false;
            }
        }
    }

    public final void J() {
        if (this.f1265t == null) {
            return;
        }
        this.f1241E = false;
        this.F = false;
        this.f1247L.f1282h = false;
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                abstractComponentCallbacksC0075q.f1419t.J();
            }
        }
    }

    public final boolean K() {
        return L(-1, 0);
    }

    public final boolean L(int i2, int i3) {
        x(false);
        w(true);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1268w;
        if (abstractComponentCallbacksC0075q != null && i2 < 0 && abstractComponentCallbacksC0075q.g().K()) {
            return true;
        }
        boolean zM = M(this.f1244I, this.f1245J, i2, i3);
        if (zM) {
            this.b = true;
            try {
                O(this.f1244I, this.f1245J);
                d();
            } catch (Throwable th) {
                d();
                throw th;
            }
        }
        Z();
        if (this.f1243H) {
            this.f1243H = false;
            X();
        }
        ((HashMap) this.f1250c.b).values().removeAll(Collections.singleton(null));
        return zM;
    }

    public final boolean M(ArrayList arrayList, ArrayList arrayList2, int i2, int i3) {
        boolean z2 = (i3 & 1) != 0;
        ArrayList arrayList3 = this.f1251d;
        int size = -1;
        if (arrayList3 != null && !arrayList3.isEmpty()) {
            if (i2 < 0) {
                size = z2 ? 0 : this.f1251d.size() - 1;
            } else {
                int size2 = this.f1251d.size() - 1;
                while (size2 >= 0) {
                    C0059a c0059a = (C0059a) this.f1251d.get(size2);
                    if (i2 >= 0 && i2 == c0059a.f1330r) {
                        break;
                    }
                    size2--;
                }
                if (size2 >= 0) {
                    if (z2) {
                        while (size2 > 0) {
                            C0059a c0059a2 = (C0059a) this.f1251d.get(size2 - 1);
                            if (i2 < 0 || i2 != c0059a2.f1330r) {
                                break;
                            }
                            size2--;
                        }
                    } else if (size2 != this.f1251d.size() - 1) {
                        size2++;
                    }
                    size = size2;
                } else {
                    size = size2;
                }
            }
        }
        if (size < 0) {
            return false;
        }
        for (int size3 = this.f1251d.size() - 1; size3 >= size; size3--) {
            arrayList.add((C0059a) this.f1251d.remove(size3));
            arrayList2.add(Boolean.TRUE);
        }
        return true;
    }

    public final void N(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "remove: " + abstractComponentCallbacksC0075q + " nesting=" + abstractComponentCallbacksC0075q.f1416q);
        }
        boolean zO = abstractComponentCallbacksC0075q.o();
        if (abstractComponentCallbacksC0075q.f1425z && zO) {
            return;
        }
        H0.n nVar = this.f1250c;
        synchronized (((ArrayList) nVar.f260a)) {
            ((ArrayList) nVar.f260a).remove(abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1410k = false;
        if (E(abstractComponentCallbacksC0075q)) {
            this.f1240D = true;
        }
        abstractComponentCallbacksC0075q.f1411l = true;
        V(abstractComponentCallbacksC0075q);
    }

    public final void O(ArrayList arrayList, ArrayList arrayList2) {
        if (arrayList.isEmpty()) {
            return;
        }
        if (arrayList.size() != arrayList2.size()) {
            throw new IllegalStateException("Internal error with the back stack records");
        }
        int size = arrayList.size();
        int i2 = 0;
        int i3 = 0;
        while (i2 < size) {
            if (!((C0059a) arrayList.get(i2)).f1327o) {
                if (i3 != i2) {
                    y(arrayList, arrayList2, i3, i2);
                }
                i3 = i2 + 1;
                if (((Boolean) arrayList2.get(i2)).booleanValue()) {
                    while (i3 < size && ((Boolean) arrayList2.get(i3)).booleanValue() && !((C0059a) arrayList.get(i3)).f1327o) {
                        i3++;
                    }
                }
                y(arrayList, arrayList2, i2, i3);
                i2 = i3 - 1;
            }
            i2++;
        }
        if (i3 != size) {
            y(arrayList, arrayList2, i3, size);
        }
    }

    public final void P(Parcelable parcelable) {
        int i2;
        B.i iVar;
        int i3;
        L l2;
        Bundle bundle;
        Bundle bundle2;
        Bundle bundle3 = (Bundle) parcelable;
        for (String str : bundle3.keySet()) {
            if (str.startsWith("result_") && (bundle2 = bundle3.getBundle(str)) != null) {
                bundle2.setClassLoader(this.f1265t.f1427h.getClassLoader());
                this.f1256k.put(str.substring(7), bundle2);
            }
        }
        ArrayList<K> arrayList = new ArrayList();
        for (String str2 : bundle3.keySet()) {
            if (str2.startsWith("fragment_") && (bundle = bundle3.getBundle(str2)) != null) {
                bundle.setClassLoader(this.f1265t.f1427h.getClassLoader());
                arrayList.add((K) bundle.getParcelable("state"));
            }
        }
        H0.n nVar = this.f1250c;
        HashMap map = (HashMap) nVar.f261c;
        map.clear();
        for (K k2 : arrayList) {
            map.put(k2.f1283h, k2);
        }
        H h2 = (H) bundle3.getParcelable("state");
        if (h2 == null) {
            return;
        }
        HashMap map2 = (HashMap) nVar.b;
        map2.clear();
        Iterator it = h2.g.iterator();
        while (true) {
            boolean zHasNext = it.hasNext();
            i2 = 2;
            iVar = this.f1257l;
            if (!zHasNext) {
                break;
            }
            K k3 = (K) ((HashMap) nVar.f261c).remove((String) it.next());
            if (k3 != null) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = (AbstractComponentCallbacksC0075q) this.f1247L.f1279c.get(k3.f1283h);
                if (abstractComponentCallbacksC0075q != null) {
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "restoreSaveState: re-attaching retained " + abstractComponentCallbacksC0075q);
                    }
                    l2 = new L(iVar, nVar, abstractComponentCallbacksC0075q, k3);
                } else {
                    l2 = new L(this.f1257l, this.f1250c, this.f1265t.f1427h.getClassLoader(), B(), k3);
                }
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = l2.f1296c;
                abstractComponentCallbacksC0075q2.f1417r = this;
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "restoreSaveState: active (" + abstractComponentCallbacksC0075q2.f1406e + "): " + abstractComponentCallbacksC0075q2);
                }
                l2.m(this.f1265t.f1427h.getClassLoader());
                nVar.l(l2);
                l2.f1298e = this.f1264s;
            }
        }
        I i4 = this.f1247L;
        i4.getClass();
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 : new ArrayList(i4.f1279c.values())) {
            if (map2.get(abstractComponentCallbacksC0075q3.f1406e) == null) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "Discarding retained Fragment " + abstractComponentCallbacksC0075q3 + " that was not found in the set of active Fragments " + h2.g);
                }
                this.f1247L.d(abstractComponentCallbacksC0075q3);
                abstractComponentCallbacksC0075q3.f1417r = this;
                L l3 = new L(iVar, nVar, abstractComponentCallbacksC0075q3);
                l3.f1298e = 1;
                l3.k();
                abstractComponentCallbacksC0075q3.f1411l = true;
                l3.k();
            }
        }
        ArrayList<String> arrayList2 = h2.f1272h;
        ((ArrayList) nVar.f260a).clear();
        if (arrayList2 != null) {
            for (String str3 : arrayList2) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qD = nVar.d(str3);
                if (abstractComponentCallbacksC0075qD == null) {
                    throw new IllegalStateException("No instantiated fragment for (" + str3 + ")");
                }
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "restoreSaveState: added (" + str3 + "): " + abstractComponentCallbacksC0075qD);
                }
                nVar.a(abstractComponentCallbacksC0075qD);
            }
        }
        if (h2.f1273i != null) {
            this.f1251d = new ArrayList(h2.f1273i.length);
            int i5 = 0;
            while (true) {
                C0060b[] c0060bArr = h2.f1273i;
                if (i5 >= c0060bArr.length) {
                    break;
                }
                C0060b c0060b = c0060bArr[i5];
                c0060b.getClass();
                C0059a c0059a = new C0059a(this);
                int i6 = 0;
                int i7 = 0;
                while (true) {
                    int[] iArr = c0060b.g;
                    if (i6 >= iArr.length) {
                        break;
                    }
                    M m2 = new M();
                    int i8 = i6 + 1;
                    m2.f1299a = iArr[i6];
                    if (Log.isLoggable("FragmentManager", i2)) {
                        Log.v("FragmentManager", "Instantiate " + c0059a + " op #" + i7 + " base fragment #" + iArr[i8]);
                    }
                    m2.f1303h = EnumC0089m.values()[c0060b.f1332i[i7]];
                    m2.f1304i = EnumC0089m.values()[c0060b.f1333j[i7]];
                    int i9 = i6 + 2;
                    m2.f1300c = iArr[i8] != 0;
                    int i10 = iArr[i9];
                    m2.f1301d = i10;
                    int i11 = iArr[i6 + 3];
                    m2.f1302e = i11;
                    int i12 = i6 + 5;
                    int i13 = iArr[i6 + 4];
                    m2.f = i13;
                    i6 += 6;
                    int i14 = iArr[i12];
                    m2.g = i14;
                    c0059a.b = i10;
                    c0059a.f1317c = i11;
                    c0059a.f1318d = i13;
                    c0059a.f1319e = i14;
                    c0059a.b(m2);
                    i7++;
                    i2 = 2;
                }
                c0059a.f = c0060b.f1334k;
                c0059a.f1320h = c0060b.f1335l;
                c0059a.g = true;
                c0059a.f1321i = c0060b.f1337n;
                c0059a.f1322j = c0060b.f1338o;
                c0059a.f1323k = c0060b.f1339p;
                c0059a.f1324l = c0060b.f1340q;
                c0059a.f1325m = c0060b.f1341r;
                c0059a.f1326n = c0060b.f1342s;
                c0059a.f1327o = c0060b.f1343t;
                c0059a.f1330r = c0060b.f1336m;
                int i15 = 0;
                while (true) {
                    ArrayList arrayList3 = c0060b.f1331h;
                    if (i15 >= arrayList3.size()) {
                        break;
                    }
                    String str4 = (String) arrayList3.get(i15);
                    if (str4 != null) {
                        ((M) c0059a.f1316a.get(i15)).b = nVar.d(str4);
                    }
                    i15++;
                }
                c0059a.c(1);
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "restoreAllState: back stack #" + i5 + " (index " + c0059a.f1330r + "): " + c0059a);
                    PrintWriter printWriter = new PrintWriter(new O());
                    c0059a.d("  ", printWriter, false);
                    printWriter.close();
                }
                this.f1251d.add(c0059a);
                i5++;
                i2 = 2;
            }
            i3 = 0;
        } else {
            i3 = 0;
            this.f1251d = null;
        }
        this.f1254i.set(h2.f1274j);
        String str5 = h2.f1275k;
        if (str5 != null) {
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qD2 = nVar.d(str5);
            this.f1268w = abstractComponentCallbacksC0075qD2;
            q(abstractComponentCallbacksC0075qD2);
        }
        ArrayList arrayList4 = h2.f1276l;
        if (arrayList4 != null) {
            for (int i16 = i3; i16 < arrayList4.size(); i16++) {
                this.f1255j.put((String) arrayList4.get(i16), (C0061c) h2.f1277m.get(i16));
            }
        }
        this.f1239C = new ArrayDeque(h2.f1278n);
    }

    public final Bundle Q() {
        int i2;
        ArrayList arrayList;
        C0060b[] c0060bArr;
        int size;
        Bundle bundle = new Bundle();
        Iterator it = e().iterator();
        while (true) {
            if (!it.hasNext()) {
                break;
            }
            C0067i c0067i = (C0067i) it.next();
            if (c0067i.f1359e) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "SpecialEffectsController: Forcing postponed operations");
                }
                c0067i.f1359e = false;
                c0067i.c();
            }
        }
        Iterator it2 = e().iterator();
        while (it2.hasNext()) {
            ((C0067i) it2.next()).e();
        }
        x(true);
        this.f1241E = true;
        this.f1247L.f1282h = true;
        H0.n nVar = this.f1250c;
        nVar.getClass();
        HashMap map = (HashMap) nVar.b;
        ArrayList arrayList2 = new ArrayList(map.size());
        Iterator it3 = map.values().iterator();
        while (true) {
            if (!it3.hasNext()) {
                break;
            }
            L l2 = (L) it3.next();
            if (l2 != null) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
                K k2 = new K(abstractComponentCallbacksC0075q);
                if (abstractComponentCallbacksC0075q.f1403a <= -1 || k2.f1294s != null) {
                    k2.f1294s = abstractComponentCallbacksC0075q.b;
                } else {
                    Bundle bundle2 = new Bundle();
                    abstractComponentCallbacksC0075q.x(bundle2);
                    abstractComponentCallbacksC0075q.f1400P.c(bundle2);
                    bundle2.putParcelable("android:support:fragments", abstractComponentCallbacksC0075q.f1419t.Q());
                    l2.f1295a.p(false);
                    Bundle bundle3 = bundle2.isEmpty() ? null : bundle2;
                    if (abstractComponentCallbacksC0075q.f1390E != null) {
                        l2.o();
                    }
                    if (abstractComponentCallbacksC0075q.f1404c != null) {
                        if (bundle3 == null) {
                            bundle3 = new Bundle();
                        }
                        bundle3.putSparseParcelableArray("android:view_state", abstractComponentCallbacksC0075q.f1404c);
                    }
                    if (abstractComponentCallbacksC0075q.f1405d != null) {
                        if (bundle3 == null) {
                            bundle3 = new Bundle();
                        }
                        bundle3.putBundle("android:view_registry_state", abstractComponentCallbacksC0075q.f1405d);
                    }
                    if (!abstractComponentCallbacksC0075q.f1391G) {
                        if (bundle3 == null) {
                            bundle3 = new Bundle();
                        }
                        bundle3.putBoolean("android:user_visible_hint", abstractComponentCallbacksC0075q.f1391G);
                    }
                    k2.f1294s = bundle3;
                    if (abstractComponentCallbacksC0075q.f1407h != null) {
                        if (bundle3 == null) {
                            k2.f1294s = new Bundle();
                        }
                        k2.f1294s.putString("android:target_state", abstractComponentCallbacksC0075q.f1407h);
                        int i3 = abstractComponentCallbacksC0075q.f1408i;
                        if (i3 != 0) {
                            k2.f1294s.putInt("android:target_req_state", i3);
                        }
                    }
                }
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = l2.f1296c;
                arrayList2.add(abstractComponentCallbacksC0075q2.f1406e);
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "Saved state of " + abstractComponentCallbacksC0075q2 + ": " + abstractComponentCallbacksC0075q2.b);
                }
            }
        }
        H0.n nVar2 = this.f1250c;
        nVar2.getClass();
        ArrayList<K> arrayList3 = new ArrayList(((HashMap) nVar2.f261c).values());
        if (!arrayList3.isEmpty()) {
            H0.n nVar3 = this.f1250c;
            synchronized (((ArrayList) nVar3.f260a)) {
                try {
                    if (((ArrayList) nVar3.f260a).isEmpty()) {
                        arrayList = null;
                    } else {
                        arrayList = new ArrayList(((ArrayList) nVar3.f260a).size());
                        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 : (ArrayList) nVar3.f260a) {
                            arrayList.add(abstractComponentCallbacksC0075q3.f1406e);
                            if (Log.isLoggable("FragmentManager", 2)) {
                                Log.v("FragmentManager", "saveAllState: adding fragment (" + abstractComponentCallbacksC0075q3.f1406e + "): " + abstractComponentCallbacksC0075q3);
                            }
                        }
                    }
                } catch (Throwable th) {
                    throw th;
                }
            }
            ArrayList arrayList4 = this.f1251d;
            if (arrayList4 == null || (size = arrayList4.size()) <= 0) {
                c0060bArr = null;
            } else {
                c0060bArr = new C0060b[size];
                for (i2 = 0; i2 < size; i2++) {
                    c0060bArr[i2] = new C0060b((C0059a) this.f1251d.get(i2));
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "saveAllState: adding back stack #" + i2 + ": " + this.f1251d.get(i2));
                    }
                }
            }
            H h2 = new H();
            h2.f1275k = null;
            ArrayList arrayList5 = new ArrayList();
            h2.f1276l = arrayList5;
            ArrayList arrayList6 = new ArrayList();
            h2.f1277m = arrayList6;
            h2.g = arrayList2;
            h2.f1272h = arrayList;
            h2.f1273i = c0060bArr;
            h2.f1274j = this.f1254i.get();
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q4 = this.f1268w;
            if (abstractComponentCallbacksC0075q4 != null) {
                h2.f1275k = abstractComponentCallbacksC0075q4.f1406e;
            }
            arrayList5.addAll(this.f1255j.keySet());
            arrayList6.addAll(this.f1255j.values());
            h2.f1278n = new ArrayList(this.f1239C);
            bundle.putParcelable("state", h2);
            for (String str : this.f1256k.keySet()) {
                bundle.putBundle("result_" + str, (Bundle) this.f1256k.get(str));
            }
            for (K k3 : arrayList3) {
                Bundle bundle4 = new Bundle();
                bundle4.putParcelable("state", k3);
                bundle.putBundle("fragment_" + k3.f1283h, bundle4);
            }
        } else if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "saveAllState: no fragments!");
        }
        return bundle;
    }

    public final void R() {
        synchronized (this.f1249a) {
            try {
                if (this.f1249a.size() == 1) {
                    this.f1265t.f1428i.removeCallbacks(this.f1248M);
                    this.f1265t.f1428i.post(this.f1248M);
                    Z();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void S(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, boolean z2) {
        ViewGroup viewGroupA = A(abstractComponentCallbacksC0075q);
        if (viewGroupA == null || !(viewGroupA instanceof FragmentContainerView)) {
            return;
        }
        ((FragmentContainerView) viewGroupA).setDrawDisappearingViewsLast(!z2);
    }

    public final void T(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, EnumC0089m enumC0089m) {
        if (abstractComponentCallbacksC0075q.equals(this.f1250c.d(abstractComponentCallbacksC0075q.f1406e)) && (abstractComponentCallbacksC0075q.f1418s == null || abstractComponentCallbacksC0075q.f1417r == this)) {
            abstractComponentCallbacksC0075q.f1396L = enumC0089m;
            return;
        }
        throw new IllegalArgumentException("Fragment " + abstractComponentCallbacksC0075q + " is not an active fragment of FragmentManager " + this);
    }

    public final void U(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (abstractComponentCallbacksC0075q != null) {
            if (!abstractComponentCallbacksC0075q.equals(this.f1250c.d(abstractComponentCallbacksC0075q.f1406e)) || (abstractComponentCallbacksC0075q.f1418s != null && abstractComponentCallbacksC0075q.f1417r != this)) {
                throw new IllegalArgumentException("Fragment " + abstractComponentCallbacksC0075q + " is not an active fragment of FragmentManager " + this);
            }
        }
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = this.f1268w;
        this.f1268w = abstractComponentCallbacksC0075q;
        q(abstractComponentCallbacksC0075q2);
        q(this.f1268w);
    }

    public final void V(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        ViewGroup viewGroupA = A(abstractComponentCallbacksC0075q);
        if (viewGroupA != null) {
            C0074p c0074p = abstractComponentCallbacksC0075q.f1392H;
            if ((c0074p == null ? 0 : c0074p.f1380e) + (c0074p == null ? 0 : c0074p.f1379d) + (c0074p == null ? 0 : c0074p.f1378c) + (c0074p == null ? 0 : c0074p.b) > 0) {
                if (viewGroupA.getTag(R.id.visible_removing_fragment_view_tag) == null) {
                    viewGroupA.setTag(R.id.visible_removing_fragment_view_tag, abstractComponentCallbacksC0075q);
                }
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = (AbstractComponentCallbacksC0075q) viewGroupA.getTag(R.id.visible_removing_fragment_view_tag);
                C0074p c0074p2 = abstractComponentCallbacksC0075q.f1392H;
                boolean z2 = c0074p2 != null ? c0074p2.f1377a : false;
                if (abstractComponentCallbacksC0075q2.f1392H == null) {
                    return;
                }
                abstractComponentCallbacksC0075q2.f().f1377a = z2;
            }
        }
    }

    public final void X() {
        for (L l2 : this.f1250c.g()) {
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
            if (abstractComponentCallbacksC0075q.F) {
                if (this.b) {
                    this.f1243H = true;
                } else {
                    abstractComponentCallbacksC0075q.F = false;
                    l2.k();
                }
            }
        }
    }

    public final void Y(IllegalStateException illegalStateException) {
        Log.e("FragmentManager", illegalStateException.getMessage());
        Log.e("FragmentManager", "Activity state:");
        PrintWriter printWriter = new PrintWriter(new O());
        C0076s c0076s = this.f1265t;
        if (c0076s == null) {
            try {
                u("  ", null, printWriter, new String[0]);
                throw illegalStateException;
            } catch (Exception e2) {
                Log.e("FragmentManager", "Failed dumping state", e2);
                throw illegalStateException;
            }
        }
        try {
            c0076s.f1430k.dump("  ", null, printWriter, new String[0]);
            throw illegalStateException;
        } catch (Exception e3) {
            Log.e("FragmentManager", "Failed dumping state", e3);
            throw illegalStateException;
        }
    }

    public final void Z() {
        synchronized (this.f1249a) {
            try {
                if (!this.f1249a.isEmpty()) {
                    y yVar = this.f1253h;
                    yVar.f1439a = true;
                    androidx.activity.t tVar = yVar.f1440c;
                    if (tVar != null) {
                        tVar.a();
                    }
                    return;
                }
                y yVar2 = this.f1253h;
                ArrayList arrayList = this.f1251d;
                yVar2.f1439a = (arrayList != null ? arrayList.size() : 0) > 0 && H(this.f1267v);
                androidx.activity.t tVar2 = yVar2.f1440c;
                if (tVar2 != null) {
                    tVar2.a();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final L a(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        String str = abstractComponentCallbacksC0075q.f1395K;
        if (str != null) {
            T.d.c(abstractComponentCallbacksC0075q, str);
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "add: " + abstractComponentCallbacksC0075q);
        }
        L lF = f(abstractComponentCallbacksC0075q);
        abstractComponentCallbacksC0075q.f1417r = this;
        H0.n nVar = this.f1250c;
        nVar.l(lF);
        if (!abstractComponentCallbacksC0075q.f1425z) {
            nVar.a(abstractComponentCallbacksC0075q);
            abstractComponentCallbacksC0075q.f1411l = false;
            if (abstractComponentCallbacksC0075q.f1390E == null) {
                abstractComponentCallbacksC0075q.f1393I = false;
            }
            if (E(abstractComponentCallbacksC0075q)) {
                this.f1240D = true;
            }
        }
        return lF;
    }

    public final void b(C0076s c0076s, P.e eVar, AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        I i2;
        String str;
        if (this.f1265t != null) {
            throw new IllegalStateException("Already attached");
        }
        this.f1265t = c0076s;
        this.f1266u = eVar;
        this.f1267v = abstractComponentCallbacksC0075q;
        CopyOnWriteArrayList copyOnWriteArrayList = this.f1258m;
        if (abstractComponentCallbacksC0075q != null) {
            copyOnWriteArrayList.add(new B(abstractComponentCallbacksC0075q));
        } else if (c0076s != null) {
            copyOnWriteArrayList.add(c0076s);
        }
        if (this.f1267v != null) {
            Z();
        }
        if (c0076s != null) {
            androidx.activity.u uVarI = c0076s.f1430k.i();
            this.g = uVarI;
            uVarI.a(abstractComponentCallbacksC0075q != null ? abstractComponentCallbacksC0075q : c0076s, this.f1253h);
        }
        if (abstractComponentCallbacksC0075q != null) {
            I i3 = abstractComponentCallbacksC0075q.f1417r.f1247L;
            HashMap map = i3.f1280d;
            I i4 = (I) map.get(abstractComponentCallbacksC0075q.f1406e);
            if (i4 == null) {
                i4 = new I(i3.f);
                map.put(abstractComponentCallbacksC0075q.f1406e, i4);
            }
            this.f1247L = i4;
        } else if (c0076s != null) {
            androidx.lifecycle.L lC = c0076s.f1430k.c();
            T0.c.e(lC, "store");
            V.a aVar = V.a.b;
            T0.c.e(aVar, "defaultCreationExtras");
            String canonicalName = I.class.getCanonicalName();
            if (canonicalName == null) {
                throw new IllegalArgumentException("Local and anonymous classes can not be ViewModels");
            }
            String strConcat = "androidx.lifecycle.ViewModelProvider.DefaultKey:".concat(canonicalName);
            T0.c.e(strConcat, "key");
            LinkedHashMap linkedHashMap = lC.f1460a;
            androidx.lifecycle.J j2 = (androidx.lifecycle.J) linkedHashMap.get(strConcat);
            if (I.class.isInstance(j2)) {
                T0.c.c(j2, "null cannot be cast to non-null type T of androidx.lifecycle.ViewModelProvider.get");
            } else {
                LinkedHashMap linkedHashMap2 = new LinkedHashMap();
                linkedHashMap2.putAll(aVar.f609a);
                linkedHashMap2.put(androidx.lifecycle.K.b, strConcat);
                try {
                    i2 = new I(true);
                } catch (AbstractMethodError unused) {
                    i2 = new I(true);
                }
                j2 = i2;
                androidx.lifecycle.J j3 = (androidx.lifecycle.J) linkedHashMap.put(strConcat, j2);
                if (j3 != null) {
                    j3.a();
                }
            }
            this.f1247L = (I) j2;
        } else {
            this.f1247L = new I(false);
        }
        I i5 = this.f1247L;
        i5.f1282h = this.f1241E || this.F;
        this.f1250c.f262d = i5;
        C0076s c0076s2 = this.f1265t;
        if (c0076s2 != null && abstractComponentCallbacksC0075q == null) {
            a0.e eVarB = c0076s2.b();
            eVarB.e("android:support:fragments", new androidx.activity.e(2, this));
            Bundle bundleC = eVarB.c("android:support:fragments");
            if (bundleC != null) {
                P(bundleC);
            }
        }
        C0076s c0076s3 = this.f1265t;
        if (c0076s3 != null) {
            AbstractActivityC0104h abstractActivityC0104h = c0076s3.f1430k;
            if (abstractComponentCallbacksC0075q != null) {
                str = abstractComponentCallbacksC0075q.f1406e + ":";
            } else {
                str = "";
            }
            String str2 = "FragmentManager:" + str;
            String strE = X.d.e(str2, "StartActivityForResult");
            C c2 = new C(2);
            x xVar = new x(this, 1);
            androidx.activity.g gVar = abstractActivityC0104h.f950j;
            this.f1271z = gVar.b(strE, c2, xVar);
            this.f1237A = gVar.b(X.d.e(str2, "StartIntentSenderForResult"), new C(0), new x(this, 2));
            this.f1238B = gVar.b(X.d.e(str2, "RequestPermissions"), new C(1), new x(this, 0));
        }
        C0076s c0076s4 = this.f1265t;
        if (c0076s4 != null) {
            c0076s4.f1430k.g(this.f1259n);
        }
        C0076s c0076s5 = this.f1265t;
        if (c0076s5 != null) {
            c0076s5.f1430k.f952l.add(this.f1260o);
        }
        C0076s c0076s6 = this.f1265t;
        if (c0076s6 != null) {
            c0076s6.f1430k.f954n.add(this.f1261p);
        }
        C0076s c0076s7 = this.f1265t;
        if (c0076s7 != null) {
            c0076s7.f1430k.f955o.add(this.f1262q);
        }
        C0076s c0076s8 = this.f1265t;
        if (c0076s8 == null || abstractComponentCallbacksC0075q != null) {
            return;
        }
        AbstractActivityC0104h abstractActivityC0104h2 = c0076s8.f1430k;
        z zVar = this.f1263r;
        C0018j c0018j = abstractActivityC0104h2.f945c;
        ((CopyOnWriteArrayList) c0018j.f460c).add(zVar);
        ((Runnable) c0018j.b).run();
    }

    public final void c(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "attach: " + abstractComponentCallbacksC0075q);
        }
        if (abstractComponentCallbacksC0075q.f1425z) {
            abstractComponentCallbacksC0075q.f1425z = false;
            if (abstractComponentCallbacksC0075q.f1410k) {
                return;
            }
            this.f1250c.a(abstractComponentCallbacksC0075q);
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "add from attach: " + abstractComponentCallbacksC0075q);
            }
            if (E(abstractComponentCallbacksC0075q)) {
                this.f1240D = true;
            }
        }
    }

    public final void d() {
        this.b = false;
        this.f1245J.clear();
        this.f1244I.clear();
    }

    public final HashSet e() {
        HashSet hashSet = new HashSet();
        Iterator it = this.f1250c.g().iterator();
        while (it.hasNext()) {
            ViewGroup viewGroup = ((L) it.next()).f1296c.f1389D;
            if (viewGroup != null) {
                hashSet.add(C0067i.f(viewGroup, C()));
            }
        }
        return hashSet;
    }

    public final L f(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        String str = abstractComponentCallbacksC0075q.f1406e;
        H0.n nVar = this.f1250c;
        L l2 = (L) ((HashMap) nVar.b).get(str);
        if (l2 != null) {
            return l2;
        }
        L l3 = new L(this.f1257l, nVar, abstractComponentCallbacksC0075q);
        l3.m(this.f1265t.f1427h.getClassLoader());
        l3.f1298e = this.f1264s;
        return l3;
    }

    public final void g(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "detach: " + abstractComponentCallbacksC0075q);
        }
        if (abstractComponentCallbacksC0075q.f1425z) {
            return;
        }
        abstractComponentCallbacksC0075q.f1425z = true;
        if (abstractComponentCallbacksC0075q.f1410k) {
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "remove from detach: " + abstractComponentCallbacksC0075q);
            }
            H0.n nVar = this.f1250c;
            synchronized (((ArrayList) nVar.f260a)) {
                ((ArrayList) nVar.f260a).remove(abstractComponentCallbacksC0075q);
            }
            abstractComponentCallbacksC0075q.f1410k = false;
            if (E(abstractComponentCallbacksC0075q)) {
                this.f1240D = true;
            }
            V(abstractComponentCallbacksC0075q);
        }
    }

    public final void h(boolean z2) {
        if (z2 && this.f1265t != null) {
            Y(new IllegalStateException("Do not call dispatchConfigurationChanged() on host. Host implements OnConfigurationChangedProvider and automatically dispatches configuration changes to fragments."));
            throw null;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                abstractComponentCallbacksC0075q.f1388C = true;
                if (z2) {
                    abstractComponentCallbacksC0075q.f1419t.h(true);
                }
            }
        }
    }

    public final boolean i() {
        if (this.f1264s < 1) {
            return false;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                if (!abstractComponentCallbacksC0075q.f1424y ? abstractComponentCallbacksC0075q.f1419t.i() : false) {
                    return true;
                }
            }
        }
        return false;
    }

    public final boolean j() {
        if (this.f1264s < 1) {
            return false;
        }
        ArrayList arrayList = null;
        boolean z2 = false;
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null && G(abstractComponentCallbacksC0075q)) {
                if (!abstractComponentCallbacksC0075q.f1424y ? abstractComponentCallbacksC0075q.f1419t.j() : false) {
                    if (arrayList == null) {
                        arrayList = new ArrayList();
                    }
                    arrayList.add(abstractComponentCallbacksC0075q);
                    z2 = true;
                }
            }
        }
        if (this.f1252e != null) {
            for (int i2 = 0; i2 < this.f1252e.size(); i2++) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = (AbstractComponentCallbacksC0075q) this.f1252e.get(i2);
                if (arrayList == null || !arrayList.contains(abstractComponentCallbacksC0075q2)) {
                    abstractComponentCallbacksC0075q2.getClass();
                }
            }
        }
        this.f1252e = arrayList;
        return z2;
    }

    public final void k() {
        Integer num;
        Integer num2;
        Integer num3;
        boolean zIsChangingConfigurations = true;
        this.f1242G = true;
        x(true);
        Iterator it = e().iterator();
        while (it.hasNext()) {
            ((C0067i) it.next()).e();
        }
        C0076s c0076s = this.f1265t;
        H0.n nVar = this.f1250c;
        if (c0076s != null) {
            zIsChangingConfigurations = ((I) nVar.f262d).g;
        } else {
            AbstractActivityC0104h abstractActivityC0104h = c0076s.f1427h;
            if (abstractActivityC0104h != null) {
                zIsChangingConfigurations = true ^ abstractActivityC0104h.isChangingConfigurations();
            }
        }
        if (zIsChangingConfigurations) {
            Iterator it2 = this.f1255j.values().iterator();
            while (it2.hasNext()) {
                for (String str : ((C0061c) it2.next()).g) {
                    I i2 = (I) nVar.f262d;
                    i2.getClass();
                    if (Log.isLoggable("FragmentManager", 3)) {
                        Log.d("FragmentManager", "Clearing non-config state for saved state of Fragment " + str);
                    }
                    i2.c(str);
                }
            }
        }
        t(-1);
        C0076s c0076s2 = this.f1265t;
        if (c0076s2 != null) {
            c0076s2.f1430k.f952l.remove(this.f1260o);
        }
        C0076s c0076s3 = this.f1265t;
        if (c0076s3 != null) {
            c0076s3.f1430k.f951k.remove(this.f1259n);
        }
        C0076s c0076s4 = this.f1265t;
        if (c0076s4 != null) {
            c0076s4.f1430k.f954n.remove(this.f1261p);
        }
        C0076s c0076s5 = this.f1265t;
        if (c0076s5 != null) {
            c0076s5.f1430k.f955o.remove(this.f1262q);
        }
        C0076s c0076s6 = this.f1265t;
        if (c0076s6 != null) {
            AbstractActivityC0104h abstractActivityC0104h2 = c0076s6.f1430k;
            z zVar = this.f1263r;
            C0018j c0018j = abstractActivityC0104h2.f945c;
            ((CopyOnWriteArrayList) c0018j.f460c).remove(zVar);
            if (((HashMap) c0018j.f461d).remove(zVar) != null) {
                throw new ClassCastException();
            }
            ((Runnable) c0018j.b).run();
        }
        this.f1265t = null;
        this.f1266u = null;
        this.f1267v = null;
        if (this.g != null) {
            Iterator it3 = this.f1253h.b.iterator();
            while (it3.hasNext()) {
                ((androidx.activity.c) it3.next()).cancel();
            }
            this.g = null;
        }
        B.i iVar = this.f1271z;
        if (iVar != null) {
            androidx.activity.g gVar = (androidx.activity.g) iVar.f24c;
            ArrayList arrayList = gVar.f938d;
            String str2 = (String) iVar.b;
            if (!arrayList.contains(str2) && (num3 = (Integer) gVar.b.remove(str2)) != null) {
                gVar.f936a.remove(num3);
            }
            gVar.f939e.remove(str2);
            HashMap map = gVar.f;
            if (map.containsKey(str2)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str2 + ": " + map.get(str2));
                map.remove(str2);
            }
            Bundle bundle = gVar.g;
            if (bundle.containsKey(str2)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str2 + ": " + bundle.getParcelable(str2));
                bundle.remove(str2);
            }
            if (gVar.f937c.get(str2) != null) {
                throw new ClassCastException();
            }
            B.i iVar2 = this.f1237A;
            androidx.activity.g gVar2 = (androidx.activity.g) iVar2.f24c;
            ArrayList arrayList2 = gVar2.f938d;
            String str3 = (String) iVar2.b;
            if (!arrayList2.contains(str3) && (num2 = (Integer) gVar2.b.remove(str3)) != null) {
                gVar2.f936a.remove(num2);
            }
            gVar2.f939e.remove(str3);
            HashMap map2 = gVar2.f;
            if (map2.containsKey(str3)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str3 + ": " + map2.get(str3));
                map2.remove(str3);
            }
            Bundle bundle2 = gVar2.g;
            if (bundle2.containsKey(str3)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str3 + ": " + bundle2.getParcelable(str3));
                bundle2.remove(str3);
            }
            if (gVar2.f937c.get(str3) != null) {
                throw new ClassCastException();
            }
            B.i iVar3 = this.f1238B;
            androidx.activity.g gVar3 = (androidx.activity.g) iVar3.f24c;
            ArrayList arrayList3 = gVar3.f938d;
            String str4 = (String) iVar3.b;
            if (!arrayList3.contains(str4) && (num = (Integer) gVar3.b.remove(str4)) != null) {
                gVar3.f936a.remove(num);
            }
            gVar3.f939e.remove(str4);
            HashMap map3 = gVar3.f;
            if (map3.containsKey(str4)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str4 + ": " + map3.get(str4));
                map3.remove(str4);
            }
            Bundle bundle3 = gVar3.g;
            if (bundle3.containsKey(str4)) {
                Log.w("ActivityResultRegistry", "Dropping pending result for request " + str4 + ": " + bundle3.getParcelable(str4));
                bundle3.remove(str4);
            }
            if (gVar3.f937c.get(str4) != null) {
                throw new ClassCastException();
            }
        }
    }

    public final void l(boolean z2) {
        if (z2 && this.f1265t != null) {
            Y(new IllegalStateException("Do not call dispatchLowMemory() on host. Host implements OnTrimMemoryProvider and automatically dispatches low memory callbacks to fragments."));
            throw null;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                abstractComponentCallbacksC0075q.f1388C = true;
                if (z2) {
                    abstractComponentCallbacksC0075q.f1419t.l(true);
                }
            }
        }
    }

    public final void m(boolean z2, boolean z3) {
        if (z3 && this.f1265t != null) {
            Y(new IllegalStateException("Do not call dispatchMultiWindowModeChanged() on host. Host implements OnMultiWindowModeChangedProvider and automatically dispatches multi-window mode changes to fragments."));
            throw null;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null && z3) {
                abstractComponentCallbacksC0075q.f1419t.m(z2, true);
            }
        }
    }

    public final void n() {
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.h()) {
            if (abstractComponentCallbacksC0075q != null) {
                abstractComponentCallbacksC0075q.n();
                abstractComponentCallbacksC0075q.f1419t.n();
            }
        }
    }

    public final boolean o() {
        if (this.f1264s < 1) {
            return false;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null) {
                if (!abstractComponentCallbacksC0075q.f1424y ? abstractComponentCallbacksC0075q.f1419t.o() : false) {
                    return true;
                }
            }
        }
        return false;
    }

    public final void p() {
        if (this.f1264s < 1) {
            return;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null && !abstractComponentCallbacksC0075q.f1424y) {
                abstractComponentCallbacksC0075q.f1419t.p();
            }
        }
    }

    public final void q(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (abstractComponentCallbacksC0075q != null) {
            if (abstractComponentCallbacksC0075q.equals(this.f1250c.d(abstractComponentCallbacksC0075q.f1406e))) {
                abstractComponentCallbacksC0075q.f1417r.getClass();
                boolean zH = H(abstractComponentCallbacksC0075q);
                Boolean bool = abstractComponentCallbacksC0075q.f1409j;
                if (bool == null || bool.booleanValue() != zH) {
                    abstractComponentCallbacksC0075q.f1409j = Boolean.valueOf(zH);
                    G g = abstractComponentCallbacksC0075q.f1419t;
                    g.Z();
                    g.q(g.f1268w);
                }
            }
        }
    }

    public final void r(boolean z2, boolean z3) {
        if (z3 && this.f1265t != null) {
            Y(new IllegalStateException("Do not call dispatchPictureInPictureModeChanged() on host. Host implements OnPictureInPictureModeChangedProvider and automatically dispatches picture-in-picture mode changes to fragments."));
            throw null;
        }
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null && z3) {
                abstractComponentCallbacksC0075q.f1419t.r(z2, true);
            }
        }
    }

    public final boolean s() {
        if (this.f1264s < 1) {
            return false;
        }
        boolean z2 = false;
        for (AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q : this.f1250c.i()) {
            if (abstractComponentCallbacksC0075q != null && G(abstractComponentCallbacksC0075q)) {
                if (!abstractComponentCallbacksC0075q.f1424y ? abstractComponentCallbacksC0075q.f1419t.s() : false) {
                    z2 = true;
                }
            }
        }
        return z2;
    }

    public final void t(int i2) {
        try {
            this.b = true;
            for (L l2 : ((HashMap) this.f1250c.b).values()) {
                if (l2 != null) {
                    l2.f1298e = i2;
                }
            }
            I(i2, false);
            Iterator it = e().iterator();
            while (it.hasNext()) {
                ((C0067i) it.next()).e();
            }
            this.b = false;
            x(true);
        } catch (Throwable th) {
            this.b = false;
            throw th;
        }
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder(128);
        sb.append("FragmentManager{");
        sb.append(Integer.toHexString(System.identityHashCode(this)));
        sb.append(" in ");
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            sb.append(abstractComponentCallbacksC0075q.getClass().getSimpleName());
            sb.append("{");
            sb.append(Integer.toHexString(System.identityHashCode(this.f1267v)));
            sb.append("}");
        } else {
            C0076s c0076s = this.f1265t;
            if (c0076s != null) {
                sb.append(c0076s.getClass().getSimpleName());
                sb.append("{");
                sb.append(Integer.toHexString(System.identityHashCode(this.f1265t)));
                sb.append("}");
            } else {
                sb.append("null");
            }
        }
        sb.append("}}");
        return sb.toString();
    }

    public final void u(String str, FileDescriptor fileDescriptor, PrintWriter printWriter, String[] strArr) {
        int size;
        int size2;
        String str2;
        String strE = X.d.e(str, "    ");
        H0.n nVar = this.f1250c;
        nVar.getClass();
        String str3 = str + "    ";
        HashMap map = (HashMap) nVar.b;
        if (!map.isEmpty()) {
            printWriter.print(str);
            printWriter.println("Active Fragments:");
            for (L l2 : map.values()) {
                printWriter.print(str);
                if (l2 != null) {
                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
                    printWriter.println(abstractComponentCallbacksC0075q);
                    abstractComponentCallbacksC0075q.getClass();
                    printWriter.print(str3);
                    printWriter.print("mFragmentId=#");
                    printWriter.print(Integer.toHexString(abstractComponentCallbacksC0075q.f1421v));
                    printWriter.print(" mContainerId=#");
                    printWriter.print(Integer.toHexString(abstractComponentCallbacksC0075q.f1422w));
                    printWriter.print(" mTag=");
                    printWriter.println(abstractComponentCallbacksC0075q.f1423x);
                    printWriter.print(str3);
                    printWriter.print("mState=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1403a);
                    printWriter.print(" mWho=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1406e);
                    printWriter.print(" mBackStackNesting=");
                    printWriter.println(abstractComponentCallbacksC0075q.f1416q);
                    printWriter.print(str3);
                    printWriter.print("mAdded=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1410k);
                    printWriter.print(" mRemoving=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1411l);
                    printWriter.print(" mFromLayout=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1412m);
                    printWriter.print(" mInLayout=");
                    printWriter.println(abstractComponentCallbacksC0075q.f1413n);
                    printWriter.print(str3);
                    printWriter.print("mHidden=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1424y);
                    printWriter.print(" mDetached=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1425z);
                    printWriter.print(" mMenuVisible=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1387B);
                    printWriter.print(" mHasMenu=");
                    printWriter.println(false);
                    printWriter.print(str3);
                    printWriter.print("mRetainInstance=");
                    printWriter.print(abstractComponentCallbacksC0075q.f1386A);
                    printWriter.print(" mUserVisibleHint=");
                    printWriter.println(abstractComponentCallbacksC0075q.f1391G);
                    if (abstractComponentCallbacksC0075q.f1417r != null) {
                        printWriter.print(str3);
                        printWriter.print("mFragmentManager=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1417r);
                    }
                    if (abstractComponentCallbacksC0075q.f1418s != null) {
                        printWriter.print(str3);
                        printWriter.print("mHost=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1418s);
                    }
                    if (abstractComponentCallbacksC0075q.f1420u != null) {
                        printWriter.print(str3);
                        printWriter.print("mParentFragment=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1420u);
                    }
                    if (abstractComponentCallbacksC0075q.f != null) {
                        printWriter.print(str3);
                        printWriter.print("mArguments=");
                        printWriter.println(abstractComponentCallbacksC0075q.f);
                    }
                    if (abstractComponentCallbacksC0075q.b != null) {
                        printWriter.print(str3);
                        printWriter.print("mSavedFragmentState=");
                        printWriter.println(abstractComponentCallbacksC0075q.b);
                    }
                    if (abstractComponentCallbacksC0075q.f1404c != null) {
                        printWriter.print(str3);
                        printWriter.print("mSavedViewState=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1404c);
                    }
                    if (abstractComponentCallbacksC0075q.f1405d != null) {
                        printWriter.print(str3);
                        printWriter.print("mSavedViewRegistryState=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1405d);
                    }
                    Object objD = abstractComponentCallbacksC0075q.g;
                    if (objD == null) {
                        G g = abstractComponentCallbacksC0075q.f1417r;
                        objD = (g == null || (str2 = abstractComponentCallbacksC0075q.f1407h) == null) ? null : g.f1250c.d(str2);
                    }
                    if (objD != null) {
                        printWriter.print(str3);
                        printWriter.print("mTarget=");
                        printWriter.print(objD);
                        printWriter.print(" mTargetRequestCode=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1408i);
                    }
                    printWriter.print(str3);
                    printWriter.print("mPopDirection=");
                    C0074p c0074p = abstractComponentCallbacksC0075q.f1392H;
                    printWriter.println(c0074p == null ? false : c0074p.f1377a);
                    C0074p c0074p2 = abstractComponentCallbacksC0075q.f1392H;
                    if ((c0074p2 == null ? 0 : c0074p2.b) != 0) {
                        printWriter.print(str3);
                        printWriter.print("getEnterAnim=");
                        C0074p c0074p3 = abstractComponentCallbacksC0075q.f1392H;
                        printWriter.println(c0074p3 == null ? 0 : c0074p3.b);
                    }
                    C0074p c0074p4 = abstractComponentCallbacksC0075q.f1392H;
                    if ((c0074p4 == null ? 0 : c0074p4.f1378c) != 0) {
                        printWriter.print(str3);
                        printWriter.print("getExitAnim=");
                        C0074p c0074p5 = abstractComponentCallbacksC0075q.f1392H;
                        printWriter.println(c0074p5 == null ? 0 : c0074p5.f1378c);
                    }
                    C0074p c0074p6 = abstractComponentCallbacksC0075q.f1392H;
                    if ((c0074p6 == null ? 0 : c0074p6.f1379d) != 0) {
                        printWriter.print(str3);
                        printWriter.print("getPopEnterAnim=");
                        C0074p c0074p7 = abstractComponentCallbacksC0075q.f1392H;
                        printWriter.println(c0074p7 == null ? 0 : c0074p7.f1379d);
                    }
                    C0074p c0074p8 = abstractComponentCallbacksC0075q.f1392H;
                    if ((c0074p8 == null ? 0 : c0074p8.f1380e) != 0) {
                        printWriter.print(str3);
                        printWriter.print("getPopExitAnim=");
                        C0074p c0074p9 = abstractComponentCallbacksC0075q.f1392H;
                        printWriter.println(c0074p9 == null ? 0 : c0074p9.f1380e);
                    }
                    if (abstractComponentCallbacksC0075q.f1389D != null) {
                        printWriter.print(str3);
                        printWriter.print("mContainer=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1389D);
                    }
                    if (abstractComponentCallbacksC0075q.f1390E != null) {
                        printWriter.print(str3);
                        printWriter.print("mView=");
                        printWriter.println(abstractComponentCallbacksC0075q.f1390E);
                    }
                    if (abstractComponentCallbacksC0075q.h() != null) {
                        B.i.y(abstractComponentCallbacksC0075q).v(str3, printWriter);
                    }
                    printWriter.print(str3);
                    printWriter.println("Child " + abstractComponentCallbacksC0075q.f1419t + ":");
                    abstractComponentCallbacksC0075q.f1419t.u(X.d.e(str3, "  "), fileDescriptor, printWriter, strArr);
                } else {
                    printWriter.println("null");
                }
            }
        }
        ArrayList arrayList = (ArrayList) nVar.f260a;
        int size3 = arrayList.size();
        if (size3 > 0) {
            printWriter.print(str);
            printWriter.println("Added Fragments:");
            for (int i2 = 0; i2 < size3; i2++) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = (AbstractComponentCallbacksC0075q) arrayList.get(i2);
                printWriter.print(str);
                printWriter.print("  #");
                printWriter.print(i2);
                printWriter.print(": ");
                printWriter.println(abstractComponentCallbacksC0075q2.toString());
            }
        }
        ArrayList arrayList2 = this.f1252e;
        if (arrayList2 != null && (size2 = arrayList2.size()) > 0) {
            printWriter.print(str);
            printWriter.println("Fragments Created Menus:");
            for (int i3 = 0; i3 < size2; i3++) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 = (AbstractComponentCallbacksC0075q) this.f1252e.get(i3);
                printWriter.print(str);
                printWriter.print("  #");
                printWriter.print(i3);
                printWriter.print(": ");
                printWriter.println(abstractComponentCallbacksC0075q3.toString());
            }
        }
        ArrayList arrayList3 = this.f1251d;
        if (arrayList3 != null && (size = arrayList3.size()) > 0) {
            printWriter.print(str);
            printWriter.println("Back Stack:");
            for (int i4 = 0; i4 < size; i4++) {
                C0059a c0059a = (C0059a) this.f1251d.get(i4);
                printWriter.print(str);
                printWriter.print("  #");
                printWriter.print(i4);
                printWriter.print(": ");
                printWriter.println(c0059a.toString());
                c0059a.d(strE, printWriter, true);
            }
        }
        printWriter.print(str);
        printWriter.println("Back Stack Index: " + this.f1254i.get());
        synchronized (this.f1249a) {
            try {
                int size4 = this.f1249a.size();
                if (size4 > 0) {
                    printWriter.print(str);
                    printWriter.println("Pending Actions:");
                    for (int i5 = 0; i5 < size4; i5++) {
                        Object obj = (E) this.f1249a.get(i5);
                        printWriter.print(str);
                        printWriter.print("  #");
                        printWriter.print(i5);
                        printWriter.print(": ");
                        printWriter.println(obj);
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
        printWriter.print(str);
        printWriter.println("FragmentManager misc state:");
        printWriter.print(str);
        printWriter.print("  mHost=");
        printWriter.println(this.f1265t);
        printWriter.print(str);
        printWriter.print("  mContainer=");
        printWriter.println(this.f1266u);
        if (this.f1267v != null) {
            printWriter.print(str);
            printWriter.print("  mParent=");
            printWriter.println(this.f1267v);
        }
        printWriter.print(str);
        printWriter.print("  mCurState=");
        printWriter.print(this.f1264s);
        printWriter.print(" mStateSaved=");
        printWriter.print(this.f1241E);
        printWriter.print(" mStopped=");
        printWriter.print(this.F);
        printWriter.print(" mDestroyed=");
        printWriter.println(this.f1242G);
        if (this.f1240D) {
            printWriter.print(str);
            printWriter.print("  mNeedMenuInvalidate=");
            printWriter.println(this.f1240D);
        }
    }

    public final void v(E e2, boolean z2) {
        if (!z2) {
            if (this.f1265t == null) {
                if (!this.f1242G) {
                    throw new IllegalStateException("FragmentManager has not been attached to a host.");
                }
                throw new IllegalStateException("FragmentManager has been destroyed");
            }
            if (this.f1241E || this.F) {
                throw new IllegalStateException("Can not perform this action after onSaveInstanceState");
            }
        }
        synchronized (this.f1249a) {
            try {
                if (this.f1265t == null) {
                    if (!z2) {
                        throw new IllegalStateException("Activity has been destroyed");
                    }
                } else {
                    this.f1249a.add(e2);
                    R();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void w(boolean z2) {
        if (this.b) {
            throw new IllegalStateException("FragmentManager is already executing transactions");
        }
        if (this.f1265t == null) {
            if (!this.f1242G) {
                throw new IllegalStateException("FragmentManager has not been attached to a host.");
            }
            throw new IllegalStateException("FragmentManager has been destroyed");
        }
        if (Looper.myLooper() != this.f1265t.f1428i.getLooper()) {
            throw new IllegalStateException("Must be called from main thread of fragment host");
        }
        if (!z2 && (this.f1241E || this.F)) {
            throw new IllegalStateException("Can not perform this action after onSaveInstanceState");
        }
        if (this.f1244I == null) {
            this.f1244I = new ArrayList();
            this.f1245J = new ArrayList();
        }
    }

    public final boolean x(boolean z2) {
        boolean zA;
        w(z2);
        boolean z3 = false;
        while (true) {
            ArrayList arrayList = this.f1244I;
            ArrayList arrayList2 = this.f1245J;
            synchronized (this.f1249a) {
                if (this.f1249a.isEmpty()) {
                    zA = false;
                } else {
                    try {
                        int size = this.f1249a.size();
                        zA = false;
                        for (int i2 = 0; i2 < size; i2++) {
                            zA |= ((E) this.f1249a.get(i2)).a(arrayList, arrayList2);
                        }
                        this.f1249a.clear();
                        this.f1265t.f1428i.removeCallbacks(this.f1248M);
                    } catch (Throwable th) {
                        this.f1249a.clear();
                        this.f1265t.f1428i.removeCallbacks(this.f1248M);
                        throw th;
                    }
                }
            }
            if (!zA) {
                break;
            }
            z3 = true;
            this.b = true;
            try {
                O(this.f1244I, this.f1245J);
                d();
            } catch (Throwable th2) {
                d();
                throw th2;
            }
        }
        Z();
        if (this.f1243H) {
            this.f1243H = false;
            X();
        }
        ((HashMap) this.f1250c.b).values().removeAll(Collections.singleton(null));
        return z3;
    }

    /* JADX WARN: Code duplicated, block: B:114:0x0229 A[PHI: r13
      0x0229: PHI (r13v12 int) = (r13v11 int), (r13v13 int) binds: [B:107:0x0219, B:112:0x0225] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Code duplicated, block: B:64:0x0164  */
    public final void y(ArrayList arrayList, ArrayList arrayList2, int i2, int i3) {
        ViewGroup viewGroup;
        H0.n nVar;
        H0.n nVar2;
        int i4;
        int i5;
        ArrayList arrayList3 = arrayList;
        boolean z2 = ((C0059a) arrayList3.get(i2)).f1327o;
        ArrayList arrayList4 = this.f1246K;
        if (arrayList4 == null) {
            this.f1246K = new ArrayList();
        } else {
            arrayList4.clear();
        }
        ArrayList arrayList5 = this.f1246K;
        H0.n nVar3 = this.f1250c;
        arrayList5.addAll(nVar3.i());
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1268w;
        int i6 = i2;
        boolean z3 = false;
        while (true) {
            int i7 = 1;
            if (i6 >= i3) {
                H0.n nVar4 = nVar3;
                this.f1246K.clear();
                if (!z2 && this.f1264s >= 1) {
                    for (int i8 = i2; i8 < i3; i8++) {
                        Iterator it = ((C0059a) arrayList.get(i8)).f1316a.iterator();
                        while (it.hasNext()) {
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = ((M) it.next()).b;
                            if (abstractComponentCallbacksC0075q2 == null || abstractComponentCallbacksC0075q2.f1417r == null) {
                                nVar = nVar4;
                            } else {
                                nVar = nVar4;
                                nVar.l(f(abstractComponentCallbacksC0075q2));
                            }
                            nVar4 = nVar;
                        }
                    }
                }
                for (int i9 = i2; i9 < i3; i9++) {
                    C0059a c0059a = (C0059a) arrayList.get(i9);
                    if (((Boolean) arrayList2.get(i9)).booleanValue()) {
                        c0059a.c(-1);
                        ArrayList arrayList6 = c0059a.f1316a;
                        boolean z4 = true;
                        for (int size = arrayList6.size() - 1; size >= 0; size--) {
                            M m2 = (M) arrayList6.get(size);
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 = m2.b;
                            if (abstractComponentCallbacksC0075q3 != null) {
                                if (abstractComponentCallbacksC0075q3.f1392H != null) {
                                    abstractComponentCallbacksC0075q3.f().f1377a = z4;
                                }
                                int i10 = c0059a.f;
                                int i11 = 8194;
                                int i12 = 4097;
                                if (i10 != 4097) {
                                    if (i10 != 8194) {
                                        i11 = 4100;
                                        i12 = 8197;
                                        if (i10 != 8197) {
                                            if (i10 == 4099) {
                                                i11 = 4099;
                                            } else if (i10 != 4100) {
                                                i11 = 0;
                                            } else {
                                                i11 = i12;
                                            }
                                        }
                                    } else {
                                        i11 = i12;
                                    }
                                }
                                if (abstractComponentCallbacksC0075q3.f1392H != null || i11 != 0) {
                                    abstractComponentCallbacksC0075q3.f();
                                    abstractComponentCallbacksC0075q3.f1392H.f = i11;
                                }
                                abstractComponentCallbacksC0075q3.f();
                                abstractComponentCallbacksC0075q3.f1392H.getClass();
                            }
                            int i13 = m2.f1299a;
                            G g = c0059a.f1328p;
                            switch (i13) {
                                case 1:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    z4 = true;
                                    g.S(abstractComponentCallbacksC0075q3, true);
                                    g.N(abstractComponentCallbacksC0075q3);
                                    break;
                                case 2:
                                default:
                                    throw new IllegalArgumentException("Unknown cmd: " + m2.f1299a);
                                case 3:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    g.a(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 4:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    g.getClass();
                                    W(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 5:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    g.S(abstractComponentCallbacksC0075q3, true);
                                    g.D(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 6:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    g.c(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 7:
                                    abstractComponentCallbacksC0075q3.F(m2.f1301d, m2.f1302e, m2.f, m2.g);
                                    g.S(abstractComponentCallbacksC0075q3, true);
                                    g.g(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 8:
                                    g.U(null);
                                    z4 = true;
                                    break;
                                case 9:
                                    g.U(abstractComponentCallbacksC0075q3);
                                    z4 = true;
                                    break;
                                case 10:
                                    g.T(abstractComponentCallbacksC0075q3, m2.f1303h);
                                    z4 = true;
                                    break;
                            }
                        }
                    } else {
                        c0059a.c(1);
                        ArrayList arrayList7 = c0059a.f1316a;
                        int size2 = arrayList7.size();
                        for (int i14 = 0; i14 < size2; i14++) {
                            M m3 = (M) arrayList7.get(i14);
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q4 = m3.b;
                            if (abstractComponentCallbacksC0075q4 != null) {
                                if (abstractComponentCallbacksC0075q4.f1392H != null) {
                                    abstractComponentCallbacksC0075q4.f().f1377a = false;
                                }
                                int i15 = c0059a.f;
                                if (abstractComponentCallbacksC0075q4.f1392H != null || i15 != 0) {
                                    abstractComponentCallbacksC0075q4.f();
                                    abstractComponentCallbacksC0075q4.f1392H.f = i15;
                                }
                                abstractComponentCallbacksC0075q4.f();
                                abstractComponentCallbacksC0075q4.f1392H.getClass();
                            }
                            int i16 = m3.f1299a;
                            G g2 = c0059a.f1328p;
                            switch (i16) {
                                case 1:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.S(abstractComponentCallbacksC0075q4, false);
                                    g2.a(abstractComponentCallbacksC0075q4);
                                    break;
                                case 2:
                                default:
                                    throw new IllegalArgumentException("Unknown cmd: " + m3.f1299a);
                                case 3:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.N(abstractComponentCallbacksC0075q4);
                                    break;
                                case 4:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.D(abstractComponentCallbacksC0075q4);
                                    break;
                                case 5:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.S(abstractComponentCallbacksC0075q4, false);
                                    W(abstractComponentCallbacksC0075q4);
                                    break;
                                case 6:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.g(abstractComponentCallbacksC0075q4);
                                    break;
                                case 7:
                                    abstractComponentCallbacksC0075q4.F(m3.f1301d, m3.f1302e, m3.f, m3.g);
                                    g2.S(abstractComponentCallbacksC0075q4, false);
                                    g2.c(abstractComponentCallbacksC0075q4);
                                    break;
                                case 8:
                                    g2.U(abstractComponentCallbacksC0075q4);
                                    break;
                                case 9:
                                    g2.U(null);
                                    break;
                                case 10:
                                    g2.T(abstractComponentCallbacksC0075q4, m3.f1304i);
                                    break;
                            }
                        }
                    }
                }
                boolean zBooleanValue = ((Boolean) arrayList2.get(i3 - 1)).booleanValue();
                for (int i17 = i2; i17 < i3; i17++) {
                    C0059a c0059a2 = (C0059a) arrayList.get(i17);
                    if (zBooleanValue) {
                        for (int size3 = c0059a2.f1316a.size() - 1; size3 >= 0; size3--) {
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q5 = ((M) c0059a2.f1316a.get(size3)).b;
                            if (abstractComponentCallbacksC0075q5 != null) {
                                f(abstractComponentCallbacksC0075q5).k();
                            }
                        }
                    } else {
                        Iterator it2 = c0059a2.f1316a.iterator();
                        while (it2.hasNext()) {
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q6 = ((M) it2.next()).b;
                            if (abstractComponentCallbacksC0075q6 != null) {
                                f(abstractComponentCallbacksC0075q6).k();
                            }
                        }
                    }
                }
                I(this.f1264s, true);
                HashSet<C0067i> hashSet = new HashSet();
                for (int i18 = i2; i18 < i3; i18++) {
                    Iterator it3 = ((C0059a) arrayList.get(i18)).f1316a.iterator();
                    while (it3.hasNext()) {
                        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q7 = ((M) it3.next()).b;
                        if (abstractComponentCallbacksC0075q7 != null && (viewGroup = abstractComponentCallbacksC0075q7.f1389D) != null) {
                            hashSet.add(C0067i.f(viewGroup, C()));
                        }
                    }
                }
                for (C0067i c0067i : hashSet) {
                    c0067i.f1358d = zBooleanValue;
                    synchronized (c0067i.b) {
                        try {
                            c0067i.g();
                            c0067i.f1359e = false;
                            for (int size4 = c0067i.b.size() - 1; size4 >= 0; size4--) {
                                Q q2 = (Q) c0067i.b.get(size4);
                                int iC = X.d.c(q2.f1312c.f1390E);
                                if (q2.f1311a == 2 && iC != 2) {
                                    C0074p c0074p = q2.f1312c.f1392H;
                                    c0067i.f1359e = false;
                                }
                            }
                        } catch (Throwable th) {
                            throw th;
                        }
                    }
                    c0067i.c();
                }
                for (int i19 = i2; i19 < i3; i19++) {
                    C0059a c0059a3 = (C0059a) arrayList.get(i19);
                    if (((Boolean) arrayList2.get(i19)).booleanValue() && c0059a3.f1330r >= 0) {
                        c0059a3.f1330r = -1;
                    }
                    c0059a3.getClass();
                }
                return;
            }
            C0059a c0059a4 = (C0059a) arrayList3.get(i6);
            if (((Boolean) arrayList2.get(i6)).booleanValue()) {
                nVar2 = nVar3;
                int i20 = 1;
                ArrayList arrayList8 = this.f1246K;
                ArrayList arrayList9 = c0059a4.f1316a;
                int size5 = arrayList9.size() - 1;
                while (size5 >= 0) {
                    M m4 = (M) arrayList9.get(size5);
                    int i21 = m4.f1299a;
                    if (i21 != i20) {
                        if (i21 != 3) {
                            switch (i21) {
                                case 6:
                                    arrayList8.add(m4.b);
                                    break;
                                case 8:
                                    abstractComponentCallbacksC0075q = null;
                                    break;
                                case 9:
                                    abstractComponentCallbacksC0075q = m4.b;
                                    break;
                                case 10:
                                    m4.f1304i = m4.f1303h;
                                    break;
                            }
                        } else {
                            arrayList8.add(m4.b);
                        }
                        size5--;
                        i20 = 1;
                    }
                    arrayList8.remove(m4.b);
                    size5--;
                    i20 = 1;
                }
            } else {
                ArrayList arrayList10 = this.f1246K;
                int i22 = 0;
                while (true) {
                    ArrayList arrayList11 = c0059a4.f1316a;
                    if (i22 < arrayList11.size()) {
                        M m5 = (M) arrayList11.get(i22);
                        int i23 = m5.f1299a;
                        if (i23 != i7) {
                            if (i23 != 2) {
                                if (i23 == 3 || i23 == 6) {
                                    arrayList10.remove(m5.b);
                                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q8 = m5.b;
                                    if (abstractComponentCallbacksC0075q8 == abstractComponentCallbacksC0075q) {
                                        arrayList11.add(i22, new M(9, abstractComponentCallbacksC0075q8));
                                        i22++;
                                        nVar3 = nVar3;
                                        i4 = 1;
                                        abstractComponentCallbacksC0075q = null;
                                    }
                                } else if (i23 == 7) {
                                    i4 = 1;
                                } else if (i23 == 8) {
                                    arrayList11.add(i22, new M(9, abstractComponentCallbacksC0075q, 0));
                                    m5.f1300c = true;
                                    i22++;
                                    abstractComponentCallbacksC0075q = m5.b;
                                }
                                nVar3 = nVar3;
                                i4 = 1;
                            } else {
                                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q9 = m5.b;
                                int i24 = abstractComponentCallbacksC0075q9.f1422w;
                                int size6 = arrayList10.size() - 1;
                                boolean z5 = false;
                                while (size6 >= 0) {
                                    H0.n nVar5 = nVar3;
                                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q10 = (AbstractComponentCallbacksC0075q) arrayList10.get(size6);
                                    if (abstractComponentCallbacksC0075q10.f1422w != i24) {
                                        i24 = i24;
                                    } else if (abstractComponentCallbacksC0075q10 == abstractComponentCallbacksC0075q9) {
                                        i24 = i24;
                                        z5 = true;
                                    } else {
                                        if (abstractComponentCallbacksC0075q10 == abstractComponentCallbacksC0075q) {
                                            arrayList11.add(i22, new M(9, abstractComponentCallbacksC0075q10, 0));
                                            i22++;
                                            i5 = 0;
                                            abstractComponentCallbacksC0075q = null;
                                        } else {
                                            i5 = 0;
                                        }
                                        M m6 = new M(3, abstractComponentCallbacksC0075q10, i5);
                                        m6.f1301d = m5.f1301d;
                                        m6.f = m5.f;
                                        m6.f1302e = m5.f1302e;
                                        m6.g = m5.g;
                                        arrayList11.add(i22, m6);
                                        arrayList10.remove(abstractComponentCallbacksC0075q10);
                                        i22++;
                                        abstractComponentCallbacksC0075q = abstractComponentCallbacksC0075q;
                                    }
                                    size6--;
                                    i24 = i24;
                                    nVar3 = nVar5;
                                }
                                nVar3 = nVar3;
                                i4 = 1;
                                if (z5) {
                                    arrayList11.remove(i22);
                                    i22--;
                                } else {
                                    m5.f1299a = 1;
                                    m5.f1300c = true;
                                    arrayList10.add(abstractComponentCallbacksC0075q9);
                                }
                            }
                            i22 += i4;
                            i7 = i4;
                            nVar3 = nVar3;
                        } else {
                            i4 = i7;
                        }
                        arrayList10.add(m5.b);
                        i22 += i4;
                        i7 = i4;
                        nVar3 = nVar3;
                    } else {
                        nVar2 = nVar3;
                    }
                }
            }
            z3 = z3 || c0059a4.g;
            i6++;
            arrayList3 = arrayList;
            nVar3 = nVar2;
        }
    }

    public final AbstractComponentCallbacksC0075q z(int i2) {
        H0.n nVar = this.f1250c;
        ArrayList arrayList = (ArrayList) nVar.f260a;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = (AbstractComponentCallbacksC0075q) arrayList.get(size);
            if (abstractComponentCallbacksC0075q != null && abstractComponentCallbacksC0075q.f1421v == i2) {
                return abstractComponentCallbacksC0075q;
            }
        }
        for (L l2 : ((HashMap) nVar.b).values()) {
            if (l2 != null) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = l2.f1296c;
                if (abstractComponentCallbacksC0075q2.f1421v == i2) {
                    return abstractComponentCallbacksC0075q2;
                }
            }
        }
        return null;
    }
}
