package p032t;

import X.d;
import java.util.HashSet;
import java.util.Iterator;
import p030s.h;
import p030s.i;

/* JADX INFO: loaded from: classes.dex */
public final class c {
    public final d b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f3055c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public c f3056d;
    public i g;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public HashSet f3054a = null;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f3057e = 0;
    public int f = -1;

    public c(d dVar, int i2) {
        this.b = dVar;
        this.f3055c = i2;
    }

    public final void a(c cVar, int i2) {
        b(cVar, i2, -1, false);
    }

    public final boolean b(c cVar, int i2, int i3, boolean z2) {
        if (cVar == null) {
            h();
            return true;
        }
        if (!z2 && !g(cVar)) {
            return false;
        }
        this.f3056d = cVar;
        if (cVar.f3054a == null) {
            cVar.f3054a = new HashSet();
        }
        this.f3056d.f3054a.add(this);
        if (i2 > 0) {
            this.f3057e = i2;
        } else {
            this.f3057e = 0;
        }
        this.f = i3;
        return true;
    }

    public final int c() {
        c cVar;
        if (this.b.f3078V == 8) {
            return 0;
        }
        int i2 = this.f;
        return (i2 <= -1 || (cVar = this.f3056d) == null || cVar.b.f3078V != 8) ? this.f3057e : i2;
    }

    public final c d() {
        int i2 = this.f3055c;
        int iA = h.a(i2);
        d dVar = this.b;
        switch (iA) {
            case 0:
            case 5:
            case 6:
            case 7:
            case 8:
                return null;
            case 1:
                return dVar.f3108z;
            case 2:
                return dVar.f3058A;
            case 3:
                return dVar.f3106x;
            case 4:
                return dVar.f3107y;
            default:
                throw new AssertionError(d.f(i2));
        }
    }

    public final boolean e() {
        HashSet hashSet = this.f3054a;
        if (hashSet == null) {
            return false;
        }
        Iterator it = hashSet.iterator();
        while (it.hasNext()) {
            if (((c) it.next()).d().f()) {
                return true;
            }
        }
        return false;
    }

    public final boolean f() {
        return this.f3056d != null;
    }

    public final boolean g(c cVar) {
        if (cVar == null) {
            return false;
        }
        int i2 = this.f3055c;
        d dVar = cVar.b;
        int i3 = cVar.f3055c;
        if (i3 == i2) {
            return i2 != 6 || (dVar.f3105w && this.b.f3105w);
        }
        switch (h.a(i2)) {
            case 0:
            case 5:
            case 7:
            case 8:
                return false;
            case 1:
            case 3:
                boolean z2 = i3 == 2 || i3 == 4;
                if (dVar instanceof h) {
                    return z2 || i3 == 8;
                }
                return z2;
            case 2:
            case 4:
                boolean z3 = i3 == 3 || i3 == 5;
                if (dVar instanceof h) {
                    return z3 || i3 == 9;
                }
                return z3;
            case 6:
                return (i3 == 6 || i3 == 8 || i3 == 9) ? false : true;
            default:
                throw new AssertionError(d.f(i2));
        }
    }

    public final void h() {
        HashSet hashSet;
        c cVar = this.f3056d;
        if (cVar != null && (hashSet = cVar.f3054a) != null) {
            hashSet.remove(this);
        }
        this.f3056d = null;
        this.f3057e = 0;
        this.f = -1;
    }

    public final void i() {
        i iVar = this.g;
        if (iVar == null) {
            this.g = new i(1);
        } else {
            iVar.c();
        }
    }

    public final String toString() {
        return this.b.f3079W + ":" + d.f(this.f3055c);
    }
}
