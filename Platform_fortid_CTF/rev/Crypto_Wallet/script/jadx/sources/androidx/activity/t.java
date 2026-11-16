package androidx.activity;

import java.io.Serializable;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class t implements S0.a, Serializable {
    public transient t g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Object f971h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final boolean f972i = false;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f973j = 0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ int f974k;

    public t(int i2, Object obj) {
        this.f974k = i2;
        this.f971h = obj;
    }

    @Override // S0.a
    public final Object a() {
        switch (this.f974k) {
            case 0:
                ((u) this.f971h).d();
                break;
            default:
                ((u) this.f971h).d();
                break;
        }
        return L0.d.f498c;
    }

    public final T0.a b() {
        if (this.f972i) {
            T0.f.f602a.getClass();
            return new T0.e();
        }
        T0.f.f602a.getClass();
        return new T0.b(u.class);
    }

    public final boolean equals(Object obj) {
        if (obj == this) {
            return true;
        }
        if (obj instanceof t) {
            t tVar = (t) obj;
            tVar.getClass();
            return this.f973j == tVar.f973j && T0.c.a(this.f971h, tVar.f971h) && b().equals(tVar.b());
        }
        if (!(obj instanceof t)) {
            return false;
        }
        t tVar2 = this.g;
        if (tVar2 == null) {
            T0.f.f602a.getClass();
            this.g = this;
            tVar2 = this;
        }
        return obj.equals(tVar2);
    }

    public final int hashCode() {
        b();
        return (((b().hashCode() * 31) + 986734966) * 31) + 1065238079;
    }

    public final String toString() {
        t tVar = this.g;
        if (tVar == null) {
            T0.f.f602a.getClass();
            this.g = this;
            tVar = this;
        }
        return tVar != this ? tVar.toString() : "function updateEnabledCallbacks (Kotlin reflection is not available)";
    }
}
