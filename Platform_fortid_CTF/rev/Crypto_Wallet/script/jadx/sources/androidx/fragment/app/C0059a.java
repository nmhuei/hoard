package androidx.fragment.app;

import android.util.Log;
import java.io.PrintWriter;
import java.util.ArrayList;

/* JADX INFO: renamed from: androidx.fragment.app.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0059a implements E {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ArrayList f1316a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f1317c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f1318d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1319e;
    public int f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public String f1320h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f1321i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public CharSequence f1322j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f1323k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public CharSequence f1324l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public ArrayList f1325m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public ArrayList f1326n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f1327o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final G f1328p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f1329q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f1330r;

    public C0059a(G g) {
        g.B();
        C0076s c0076s = g.f1265t;
        if (c0076s != null) {
            c0076s.f1427h.getClassLoader();
        }
        this.f1316a = new ArrayList();
        this.f1327o = false;
        this.f1330r = -1;
        this.f1328p = g;
    }

    @Override // androidx.fragment.app.E
    public final boolean a(ArrayList arrayList, ArrayList arrayList2) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Run: " + this);
        }
        arrayList.add(this);
        arrayList2.add(Boolean.FALSE);
        if (!this.g) {
            return true;
        }
        G g = this.f1328p;
        if (g.f1251d == null) {
            g.f1251d = new ArrayList();
        }
        g.f1251d.add(this);
        return true;
    }

    public final void b(M m2) {
        this.f1316a.add(m2);
        m2.f1301d = this.b;
        m2.f1302e = this.f1317c;
        m2.f = this.f1318d;
        m2.g = this.f1319e;
    }

    public final void c(int i2) {
        if (this.g) {
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "Bump nesting in " + this + " by " + i2);
            }
            ArrayList arrayList = this.f1316a;
            int size = arrayList.size();
            for (int i3 = 0; i3 < size; i3++) {
                M m2 = (M) arrayList.get(i3);
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = m2.b;
                if (abstractComponentCallbacksC0075q != null) {
                    abstractComponentCallbacksC0075q.f1416q += i2;
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "Bump nesting of " + m2.b + " to " + m2.b.f1416q);
                    }
                }
            }
        }
    }

    public final void d(String str, PrintWriter printWriter, boolean z2) {
        String str2;
        if (z2) {
            printWriter.print(str);
            printWriter.print("mName=");
            printWriter.print(this.f1320h);
            printWriter.print(" mIndex=");
            printWriter.print(this.f1330r);
            printWriter.print(" mCommitted=");
            printWriter.println(this.f1329q);
            if (this.f != 0) {
                printWriter.print(str);
                printWriter.print("mTransition=#");
                printWriter.print(Integer.toHexString(this.f));
            }
            if (this.b != 0 || this.f1317c != 0) {
                printWriter.print(str);
                printWriter.print("mEnterAnim=#");
                printWriter.print(Integer.toHexString(this.b));
                printWriter.print(" mExitAnim=#");
                printWriter.println(Integer.toHexString(this.f1317c));
            }
            if (this.f1318d != 0 || this.f1319e != 0) {
                printWriter.print(str);
                printWriter.print("mPopEnterAnim=#");
                printWriter.print(Integer.toHexString(this.f1318d));
                printWriter.print(" mPopExitAnim=#");
                printWriter.println(Integer.toHexString(this.f1319e));
            }
            if (this.f1321i != 0 || this.f1322j != null) {
                printWriter.print(str);
                printWriter.print("mBreadCrumbTitleRes=#");
                printWriter.print(Integer.toHexString(this.f1321i));
                printWriter.print(" mBreadCrumbTitleText=");
                printWriter.println(this.f1322j);
            }
            if (this.f1323k != 0 || this.f1324l != null) {
                printWriter.print(str);
                printWriter.print("mBreadCrumbShortTitleRes=#");
                printWriter.print(Integer.toHexString(this.f1323k));
                printWriter.print(" mBreadCrumbShortTitleText=");
                printWriter.println(this.f1324l);
            }
        }
        ArrayList arrayList = this.f1316a;
        if (arrayList.isEmpty()) {
            return;
        }
        printWriter.print(str);
        printWriter.println("Operations:");
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            M m2 = (M) arrayList.get(i2);
            switch (m2.f1299a) {
                case 0:
                    str2 = "NULL";
                    break;
                case 1:
                    str2 = "ADD";
                    break;
                case 2:
                    str2 = "REPLACE";
                    break;
                case 3:
                    str2 = "REMOVE";
                    break;
                case 4:
                    str2 = "HIDE";
                    break;
                case 5:
                    str2 = "SHOW";
                    break;
                case 6:
                    str2 = "DETACH";
                    break;
                case 7:
                    str2 = "ATTACH";
                    break;
                case 8:
                    str2 = "SET_PRIMARY_NAV";
                    break;
                case 9:
                    str2 = "UNSET_PRIMARY_NAV";
                    break;
                case 10:
                    str2 = "OP_SET_MAX_LIFECYCLE";
                    break;
                default:
                    str2 = "cmd=" + m2.f1299a;
                    break;
            }
            printWriter.print(str);
            printWriter.print("  Op #");
            printWriter.print(i2);
            printWriter.print(": ");
            printWriter.print(str2);
            printWriter.print(" ");
            printWriter.println(m2.b);
            if (z2) {
                if (m2.f1301d != 0 || m2.f1302e != 0) {
                    printWriter.print(str);
                    printWriter.print("enterAnim=#");
                    printWriter.print(Integer.toHexString(m2.f1301d));
                    printWriter.print(" exitAnim=#");
                    printWriter.println(Integer.toHexString(m2.f1302e));
                }
                if (m2.f != 0 || m2.g != 0) {
                    printWriter.print(str);
                    printWriter.print("popEnterAnim=#");
                    printWriter.print(Integer.toHexString(m2.f));
                    printWriter.print(" popExitAnim=#");
                    printWriter.println(Integer.toHexString(m2.g));
                }
            }
        }
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder(128);
        sb.append("BackStackEntry{");
        sb.append(Integer.toHexString(System.identityHashCode(this)));
        if (this.f1330r >= 0) {
            sb.append(" #");
            sb.append(this.f1330r);
        }
        if (this.f1320h != null) {
            sb.append(" ");
            sb.append(this.f1320h);
        }
        sb.append("}");
        return sb.toString();
    }
}
