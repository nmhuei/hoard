package androidx.lifecycle;

import java.lang.reflect.Method;

/* JADX INFO: renamed from: androidx.lifecycle.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0078b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f1465a;
    public final Method b;

    public C0078b(int i2, Method method) {
        this.f1465a = i2;
        this.b = method;
        method.setAccessible(true);
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof C0078b)) {
            return false;
        }
        C0078b c0078b = (C0078b) obj;
        return this.f1465a == c0078b.f1465a && this.b.getName().equals(c0078b.b.getName());
    }

    public final int hashCode() {
        return this.b.getName().hashCode() + (this.f1465a * 31);
    }
}
