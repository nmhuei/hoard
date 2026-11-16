package p023o;

import M0.b;
import T0.c;
import java.util.Arrays;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public final class k implements Cloneable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public /* synthetic */ int[] f2919a;
    public /* synthetic */ Object[] b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public /* synthetic */ int f2920c;

    public k() {
        int i2;
        int i3 = 4;
        while (true) {
            i2 = 40;
            if (i3 >= 32) {
                break;
            }
            int i4 = (1 << i3) - 12;
            if (40 <= i4) {
                i2 = i4;
                break;
            }
            i3++;
        }
        int i5 = i2 / 4;
        this.f2919a = new int[i5];
        this.b = new Object[i5];
    }

    public final void a(int i2, Object obj) {
        int i3 = this.f2920c;
        if (i3 != 0 && i2 <= this.f2919a[i3 - 1]) {
            c(i2, obj);
            return;
        }
        if (i3 >= this.f2919a.length) {
            int i4 = (i3 + 1) * 4;
            for (int i5 = 4; i5 < 32; i5++) {
                int i6 = (1 << i5) - 12;
                if (i4 <= i6) {
                    i4 = i6;
                    break;
                }
            }
            int i7 = i4 / 4;
            int[] iArrCopyOf = Arrays.copyOf(this.f2919a, i7);
            c.d(iArrCopyOf, "copyOf(this, newSize)");
            this.f2919a = iArrCopyOf;
            Object[] objArrCopyOf = Arrays.copyOf(this.b, i7);
            c.d(objArrCopyOf, "copyOf(this, newSize)");
            this.b = objArrCopyOf;
        }
        this.f2919a[i3] = i2;
        this.b[i3] = obj;
        this.f2920c = i3 + 1;
    }

    public final Object b(int i2) {
        Object obj;
        int iA = a.a(this.f2920c, i2, this.f2919a);
        if (iA < 0 || (obj = this.b[iA]) == i.b) {
            return null;
        }
        return obj;
    }

    public final void c(int i2, Object obj) {
        int iA = a.a(this.f2920c, i2, this.f2919a);
        if (iA >= 0) {
            this.b[iA] = obj;
            return;
        }
        int i3 = ~iA;
        int i4 = this.f2920c;
        if (i3 < i4) {
            Object[] objArr = this.b;
            if (objArr[i3] == i.b) {
                this.f2919a[i3] = i2;
                objArr[i3] = obj;
                return;
            }
        }
        if (i4 >= this.f2919a.length) {
            int i5 = (i4 + 1) * 4;
            for (int i6 = 4; i6 < 32; i6++) {
                int i7 = (1 << i6) - 12;
                if (i5 <= i7) {
                    i5 = i7;
                    break;
                }
            }
            int i8 = i5 / 4;
            int[] iArrCopyOf = Arrays.copyOf(this.f2919a, i8);
            c.d(iArrCopyOf, "copyOf(this, newSize)");
            this.f2919a = iArrCopyOf;
            Object[] objArrCopyOf = Arrays.copyOf(this.b, i8);
            c.d(objArrCopyOf, "copyOf(this, newSize)");
            this.b = objArrCopyOf;
        }
        int i9 = this.f2920c;
        if (i9 - i3 != 0) {
            int[] iArr = this.f2919a;
            int i10 = i3 + 1;
            b.A0(i10, i3, i9, iArr, iArr);
            Object[] objArr2 = this.b;
            b.B0(objArr2, objArr2, i10, i3, this.f2920c);
        }
        this.f2919a[i3] = i2;
        this.b[i3] = obj;
        this.f2920c++;
    }

    public final Object clone() throws CloneNotSupportedException {
        Object objClone = super.clone();
        c.c(objClone, "null cannot be cast to non-null type androidx.collection.SparseArrayCompat<E of androidx.collection.SparseArrayCompat>");
        k kVar = (k) objClone;
        kVar.f2919a = (int[]) this.f2919a.clone();
        kVar.b = (Object[]) this.b.clone();
        return kVar;
    }

    public final String toString() {
        int i2 = this.f2920c;
        if (i2 <= 0) {
            return "{}";
        }
        StringBuilder sb = new StringBuilder(i2 * 28);
        sb.append('{');
        int i3 = this.f2920c;
        for (int i4 = 0; i4 < i3; i4++) {
            if (i4 > 0) {
                sb.append(", ");
            }
            sb.append(this.f2919a[i4]);
            sb.append('=');
            Object obj = this.b[i4];
            if (obj != this) {
                sb.append(obj);
            } else {
                sb.append("(this Map)");
            }
        }
        sb.append('}');
        String string = sb.toString();
        c.d(string, "buffer.toString()");
        return string;
    }
}
