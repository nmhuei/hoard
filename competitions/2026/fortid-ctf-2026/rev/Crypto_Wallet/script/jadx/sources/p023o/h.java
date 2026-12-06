package p023o;

import M0.b;
import T0.c;
import X.d;
import java.util.Arrays;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public final class h implements Cloneable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public /* synthetic */ boolean f2913a;
    public /* synthetic */ long[] b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public /* synthetic */ Object[] f2914c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public /* synthetic */ int f2915d;

    public h() {
        int i2;
        int i3 = 4;
        while (true) {
            i2 = 80;
            if (i3 >= 32) {
                break;
            }
            int i4 = (1 << i3) - 12;
            if (80 <= i4) {
                i2 = i4;
                break;
            }
            i3++;
        }
        int i5 = i2 / 8;
        this.b = new long[i5];
        this.f2914c = new Object[i5];
    }

    public final void a() {
        int i2 = this.f2915d;
        Object[] objArr = this.f2914c;
        for (int i3 = 0; i3 < i2; i3++) {
            objArr[i3] = null;
        }
        this.f2915d = 0;
        this.f2913a = false;
    }

    public final Object b(long j2) {
        Object obj;
        int iB = a.b(this.b, this.f2915d, j2);
        if (iB < 0 || (obj = this.f2914c[iB]) == i.f2916a) {
            return null;
        }
        return obj;
    }

    public final long c(int i2) {
        int i3;
        if (i2 < 0 || i2 >= (i3 = this.f2915d)) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        if (this.f2913a) {
            long[] jArr = this.b;
            Object[] objArr = this.f2914c;
            int i4 = 0;
            for (int i5 = 0; i5 < i3; i5++) {
                Object obj = objArr[i5];
                if (obj != i.f2916a) {
                    if (i5 != i4) {
                        jArr[i4] = jArr[i5];
                        objArr[i4] = obj;
                        objArr[i5] = null;
                    }
                    i4++;
                }
            }
            this.f2913a = false;
            this.f2915d = i4;
        }
        return this.b[i2];
    }

    public final Object clone() throws CloneNotSupportedException {
        Object objClone = super.clone();
        c.c(objClone, "null cannot be cast to non-null type androidx.collection.LongSparseArray<E of androidx.collection.LongSparseArray>");
        h hVar = (h) objClone;
        hVar.b = (long[]) this.b.clone();
        hVar.f2914c = (Object[]) this.f2914c.clone();
        return hVar;
    }

    public final void d(long j2, Object obj) {
        int iB = a.b(this.b, this.f2915d, j2);
        if (iB >= 0) {
            this.f2914c[iB] = obj;
            return;
        }
        int i2 = ~iB;
        int i3 = this.f2915d;
        Object obj2 = i.f2916a;
        if (i2 < i3) {
            Object[] objArr = this.f2914c;
            if (objArr[i2] == obj2) {
                this.b[i2] = j2;
                objArr[i2] = obj;
                return;
            }
        }
        if (this.f2913a) {
            long[] jArr = this.b;
            if (i3 >= jArr.length) {
                Object[] objArr2 = this.f2914c;
                int i4 = 0;
                for (int i5 = 0; i5 < i3; i5++) {
                    Object obj3 = objArr2[i5];
                    if (obj3 != obj2) {
                        if (i5 != i4) {
                            jArr[i4] = jArr[i5];
                            objArr2[i4] = obj3;
                            objArr2[i5] = null;
                        }
                        i4++;
                    }
                }
                this.f2913a = false;
                this.f2915d = i4;
                i2 = ~a.b(this.b, i4, j2);
            }
        }
        int i6 = this.f2915d;
        if (i6 >= this.b.length) {
            int i7 = (i6 + 1) * 8;
            for (int i8 = 4; i8 < 32; i8++) {
                int i9 = (1 << i8) - 12;
                if (i7 <= i9) {
                    i7 = i9;
                    break;
                }
            }
            int i10 = i7 / 8;
            long[] jArrCopyOf = Arrays.copyOf(this.b, i10);
            c.d(jArrCopyOf, "copyOf(this, newSize)");
            this.b = jArrCopyOf;
            Object[] objArrCopyOf = Arrays.copyOf(this.f2914c, i10);
            c.d(objArrCopyOf, "copyOf(this, newSize)");
            this.f2914c = objArrCopyOf;
        }
        int i11 = this.f2915d - i2;
        if (i11 != 0) {
            long[] jArr2 = this.b;
            int i12 = i2 + 1;
            c.e(jArr2, "<this>");
            System.arraycopy(jArr2, i2, jArr2, i12, i11);
            Object[] objArr3 = this.f2914c;
            b.B0(objArr3, objArr3, i12, i2, this.f2915d);
        }
        this.b[i2] = j2;
        this.f2914c[i2] = obj;
        this.f2915d++;
    }

    public final int e() {
        if (this.f2913a) {
            int i2 = this.f2915d;
            long[] jArr = this.b;
            Object[] objArr = this.f2914c;
            int i3 = 0;
            for (int i4 = 0; i4 < i2; i4++) {
                Object obj = objArr[i4];
                if (obj != i.f2916a) {
                    if (i4 != i3) {
                        jArr[i3] = jArr[i4];
                        objArr[i3] = obj;
                        objArr[i4] = null;
                    }
                    i3++;
                }
            }
            this.f2913a = false;
            this.f2915d = i3;
        }
        return this.f2915d;
    }

    public final Object f(int i2) {
        int i3;
        if (i2 < 0 || i2 >= (i3 = this.f2915d)) {
            throw new IllegalArgumentException(d.d("Expected index to be within 0..size()-1, but was ", i2).toString());
        }
        if (this.f2913a) {
            long[] jArr = this.b;
            Object[] objArr = this.f2914c;
            int i4 = 0;
            for (int i5 = 0; i5 < i3; i5++) {
                Object obj = objArr[i5];
                if (obj != i.f2916a) {
                    if (i5 != i4) {
                        jArr[i4] = jArr[i5];
                        objArr[i4] = obj;
                        objArr[i5] = null;
                    }
                    i4++;
                }
            }
            this.f2913a = false;
            this.f2915d = i4;
        }
        return this.f2914c[i2];
    }

    public final String toString() {
        if (e() <= 0) {
            return "{}";
        }
        StringBuilder sb = new StringBuilder(this.f2915d * 28);
        sb.append('{');
        int i2 = this.f2915d;
        for (int i3 = 0; i3 < i2; i3++) {
            if (i3 > 0) {
                sb.append(", ");
            }
            sb.append(c(i3));
            sb.append('=');
            Object objF = f(i3);
            if (objF != sb) {
                sb.append(objF);
            } else {
                sb.append("(this Map)");
            }
        }
        sb.append('}');
        String string = sb.toString();
        c.d(string, "StringBuilder(capacity).…builderAction).toString()");
        return string;
    }
}
