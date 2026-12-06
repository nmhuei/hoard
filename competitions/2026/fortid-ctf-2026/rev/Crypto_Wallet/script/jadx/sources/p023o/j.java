package p023o;

import M0.b;
import T0.c;
import X.d;
import java.util.Arrays;
import java.util.ConcurrentModificationException;
import java.util.Map;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public class j {
    public int[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Object[] f2917h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2918i;

    public j(int i2) {
        this.g = i2 == 0 ? a.f2922a : new int[i2];
        this.f2917h = i2 == 0 ? a.b : new Object[i2 << 1];
    }

    public final int a(Object obj) {
        int i2 = this.f2918i * 2;
        Object[] objArr = this.f2917h;
        if (obj == null) {
            for (int i3 = 1; i3 < i2; i3 += 2) {
                if (objArr[i3] == null) {
                    return i3 >> 1;
                }
            }
            return -1;
        }
        for (int i4 = 1; i4 < i2; i4 += 2) {
            if (obj.equals(objArr[i4])) {
                return i4 >> 1;
            }
        }
        return -1;
    }

    public final void b(int i2) {
        int i3 = this.f2918i;
        int[] iArr = this.g;
        if (iArr.length < i2) {
            int[] iArrCopyOf = Arrays.copyOf(iArr, i2);
            c.d(iArrCopyOf, "copyOf(this, newSize)");
            this.g = iArrCopyOf;
            Object[] objArrCopyOf = Arrays.copyOf(this.f2917h, i2 * 2);
            c.d(objArrCopyOf, "copyOf(this, newSize)");
            this.f2917h = objArrCopyOf;
        }
        if (this.f2918i != i3) {
            throw new ConcurrentModificationException();
        }
    }

    public final int c(int i2, Object obj) {
        int i3 = this.f2918i;
        if (i3 == 0) {
            return -1;
        }
        int iA = a.a(i3, i2, this.g);
        if (iA < 0 || c.a(obj, this.f2917h[iA << 1])) {
            return iA;
        }
        int i4 = iA + 1;
        while (i4 < i3 && this.g[i4] == i2) {
            if (c.a(obj, this.f2917h[i4 << 1])) {
                return i4;
            }
            i4++;
        }
        for (int i5 = iA - 1; i5 >= 0 && this.g[i5] == i2; i5--) {
            if (c.a(obj, this.f2917h[i5 << 1])) {
                return i5;
            }
        }
        return ~i4;
    }

    public final void clear() {
        if (this.f2918i > 0) {
            this.g = a.f2922a;
            this.f2917h = a.b;
            this.f2918i = 0;
        }
        if (this.f2918i > 0) {
            throw new ConcurrentModificationException();
        }
    }

    public boolean containsKey(Object obj) {
        return d(obj) >= 0;
    }

    public boolean containsValue(Object obj) {
        return a(obj) >= 0;
    }

    public final int d(Object obj) {
        return obj == null ? e() : c(obj.hashCode(), obj);
    }

    public final int e() {
        int i2 = this.f2918i;
        if (i2 == 0) {
            return -1;
        }
        int iA = a.a(i2, 0, this.g);
        if (iA < 0 || this.f2917h[iA << 1] == null) {
            return iA;
        }
        int i3 = iA + 1;
        while (i3 < i2 && this.g[i3] == 0) {
            if (this.f2917h[i3 << 1] == null) {
                return i3;
            }
            i3++;
        }
        for (int i4 = iA - 1; i4 >= 0 && this.g[i4] == 0; i4--) {
            if (this.f2917h[i4 << 1] == null) {
                return i4;
            }
        }
        return ~i3;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        try {
            if (obj instanceof j) {
                int i2 = this.f2918i;
                if (i2 != ((j) obj).f2918i) {
                    return false;
                }
                j jVar = (j) obj;
                for (int i3 = 0; i3 < i2; i3++) {
                    Object objF = f(i3);
                    Object objI = i(i3);
                    Object obj2 = jVar.get(objF);
                    if (objI == null) {
                        if (obj2 != null || !jVar.containsKey(objF)) {
                            return false;
                        }
                    } else if (!objI.equals(obj2)) {
                        return false;
                    }
                }
                return true;
            }
            if (!(obj instanceof Map) || this.f2918i != ((Map) obj).size()) {
                return false;
            }
            int i4 = this.f2918i;
            for (int i5 = 0; i5 < i4; i5++) {
                Object objF2 = f(i5);
                Object objI2 = i(i5);
                Object obj3 = ((Map) obj).get(objF2);
                if (objI2 == null) {
                    if (obj3 != null || !((Map) obj).containsKey(objF2)) {
                        return false;
                    }
                } else if (!objI2.equals(obj3)) {
                    return false;
                }
            }
            return true;
        } catch (ClassCastException | NullPointerException unused) {
        }
        return false;
    }

    public final Object f(int i2) {
        if (i2 < 0 || i2 >= this.f2918i) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        return this.f2917h[i2 << 1];
    }

    public final Object g(int i2) {
        int i3;
        if (i2 < 0 || i2 >= (i3 = this.f2918i)) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        Object[] objArr = this.f2917h;
        int i4 = i2 << 1;
        Object obj = objArr[i4 + 1];
        if (i3 <= 1) {
            clear();
        } else {
            int i5 = i3 - 1;
            int[] iArr = this.g;
            if (iArr.length <= 8 || i3 >= iArr.length / 3) {
                if (i2 < i5) {
                    int i6 = i2 + 1;
                    b.A0(i2, i6, i3, iArr, iArr);
                    Object[] objArr2 = this.f2917h;
                    b.B0(objArr2, objArr2, i4, i6 << 1, i3 << 1);
                }
                Object[] objArr3 = this.f2917h;
                int i7 = i5 << 1;
                objArr3[i7] = null;
                objArr3[i7 + 1] = null;
            } else {
                int i8 = i3 > 8 ? i3 + (i3 >> 1) : 8;
                int[] iArrCopyOf = Arrays.copyOf(iArr, i8);
                c.d(iArrCopyOf, "copyOf(this, newSize)");
                this.g = iArrCopyOf;
                Object[] objArrCopyOf = Arrays.copyOf(this.f2917h, i8 << 1);
                c.d(objArrCopyOf, "copyOf(this, newSize)");
                this.f2917h = objArrCopyOf;
                if (i3 != this.f2918i) {
                    throw new ConcurrentModificationException();
                }
                if (i2 > 0) {
                    b.A0(0, 0, i2, iArr, this.g);
                    b.B0(objArr, this.f2917h, 0, 0, i4);
                }
                if (i2 < i5) {
                    int i9 = i2 + 1;
                    b.A0(i2, i9, i3, iArr, this.g);
                    b.B0(objArr, this.f2917h, i4, i9 << 1, i3 << 1);
                }
            }
            if (i3 != this.f2918i) {
                throw new ConcurrentModificationException();
            }
            this.f2918i = i5;
        }
        return obj;
    }

    public Object get(Object obj) {
        int iD = d(obj);
        if (iD >= 0) {
            return this.f2917h[(iD << 1) + 1];
        }
        return null;
    }

    public final Object getOrDefault(Object obj, Object obj2) {
        int iD = d(obj);
        return iD >= 0 ? this.f2917h[(iD << 1) + 1] : obj2;
    }

    public final Object h(int i2, Object obj) {
        if (i2 < 0 || i2 >= this.f2918i) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        int i3 = (i2 << 1) + 1;
        Object[] objArr = this.f2917h;
        Object obj2 = objArr[i3];
        objArr[i3] = obj;
        return obj2;
    }

    public final int hashCode() {
        int[] iArr = this.g;
        Object[] objArr = this.f2917h;
        int i2 = this.f2918i;
        int i3 = 1;
        int i4 = 0;
        int iHashCode = 0;
        while (i4 < i2) {
            Object obj = objArr[i3];
            iHashCode += (obj != null ? obj.hashCode() : 0) ^ iArr[i4];
            i4++;
            i3 += 2;
        }
        return iHashCode;
    }

    public final Object i(int i2) {
        if (i2 < 0 || i2 >= this.f2918i) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        return this.f2917h[(i2 << 1) + 1];
    }

    public final boolean isEmpty() {
        return this.f2918i <= 0;
    }

    public final Object put(Object obj, Object obj2) {
        int i2 = this.f2918i;
        int iHashCode = obj != null ? obj.hashCode() : 0;
        int iC = obj != null ? c(iHashCode, obj) : e();
        if (iC >= 0) {
            int i3 = (iC << 1) + 1;
            Object[] objArr = this.f2917h;
            Object obj3 = objArr[i3];
            objArr[i3] = obj2;
            return obj3;
        }
        int i4 = ~iC;
        int[] iArr = this.g;
        if (i2 >= iArr.length) {
            int i5 = 8;
            if (i2 >= 8) {
                i5 = (i2 >> 1) + i2;
            } else if (i2 < 4) {
                i5 = 4;
            }
            int[] iArrCopyOf = Arrays.copyOf(iArr, i5);
            c.d(iArrCopyOf, "copyOf(this, newSize)");
            this.g = iArrCopyOf;
            Object[] objArrCopyOf = Arrays.copyOf(this.f2917h, i5 << 1);
            c.d(objArrCopyOf, "copyOf(this, newSize)");
            this.f2917h = objArrCopyOf;
            if (i2 != this.f2918i) {
                throw new ConcurrentModificationException();
            }
        }
        if (i4 < i2) {
            int[] iArr2 = this.g;
            int i6 = i4 + 1;
            b.A0(i6, i4, i2, iArr2, iArr2);
            Object[] objArr2 = this.f2917h;
            b.B0(objArr2, objArr2, i6 << 1, i4 << 1, this.f2918i << 1);
        }
        int i7 = this.f2918i;
        if (i2 == i7) {
            int[] iArr3 = this.g;
            if (i4 < iArr3.length) {
                iArr3[i4] = iHashCode;
                Object[] objArr3 = this.f2917h;
                int i8 = i4 << 1;
                objArr3[i8] = obj;
                objArr3[i8 + 1] = obj2;
                this.f2918i = i7 + 1;
                return null;
            }
        }
        throw new ConcurrentModificationException();
    }

    public final Object putIfAbsent(Object obj, Object obj2) {
        Object obj3 = get(obj);
        return obj3 == null ? put(obj, obj2) : obj3;
    }

    public Object remove(Object obj) {
        int iD = d(obj);
        if (iD >= 0) {
            return g(iD);
        }
        return null;
    }

    public final Object replace(Object obj, Object obj2) {
        int iD = d(obj);
        if (iD >= 0) {
            return h(iD, obj2);
        }
        return null;
    }

    public final int size() {
        return this.f2918i;
    }

    public final String toString() {
        if (isEmpty()) {
            return "{}";
        }
        StringBuilder sb = new StringBuilder(this.f2918i * 28);
        sb.append('{');
        int i2 = this.f2918i;
        for (int i3 = 0; i3 < i2; i3++) {
            if (i3 > 0) {
                sb.append(", ");
            }
            Object objF = f(i3);
            if (objF != sb) {
                sb.append(objF);
            } else {
                sb.append("(this Map)");
            }
            sb.append('=');
            Object objI = i(i3);
            if (objI != sb) {
                sb.append(objI);
            } else {
                sb.append("(this Map)");
            }
        }
        sb.append('}');
        String string = sb.toString();
        c.d(string, "StringBuilder(capacity).…builderAction).toString()");
        return string;
    }

    public final boolean remove(Object obj, Object obj2) {
        int iD = d(obj);
        if (iD < 0 || !c.a(obj2, i(iD))) {
            return false;
        }
        g(iD);
        return true;
    }

    public final boolean replace(Object obj, Object obj2, Object obj3) {
        int iD = d(obj);
        if (iD < 0 || !c.a(obj2, i(iD))) {
            return false;
        }
        h(iD, obj3);
        return true;
    }
}
