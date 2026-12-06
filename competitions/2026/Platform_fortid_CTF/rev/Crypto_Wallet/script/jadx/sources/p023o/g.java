package p023o;

import M0.b;
import T0.c;
import java.lang.reflect.Array;
import java.util.Arrays;
import java.util.Collection;
import java.util.ConcurrentModificationException;
import java.util.Iterator;
import java.util.Set;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public final class g implements Collection, Set {
    public int[] g = a.f2922a;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Object[] f2911h = a.b;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2912i;

    public final void a(int i2) {
        int i3 = this.f2912i;
        Object[] objArr = this.f2911h;
        Object obj = objArr[i2];
        if (i3 <= 1) {
            clear();
            return;
        }
        int i4 = i3 - 1;
        int[] iArr = this.g;
        if (iArr.length <= 8 || i3 >= iArr.length / 3) {
            if (i2 < i4) {
                int i5 = i2 + 1;
                b.A0(i2, i5, i3, iArr, iArr);
                Object[] objArr2 = this.f2911h;
                b.B0(objArr2, objArr2, i2, i5, i3);
            }
            this.f2911h[i4] = null;
        } else {
            int i6 = i3 > 8 ? i3 + (i3 >> 1) : 8;
            int[] iArr2 = new int[i6];
            this.g = iArr2;
            this.f2911h = new Object[i6];
            if (i2 > 0) {
                b.A0(0, 0, i2, iArr, iArr2);
                b.C0(objArr, this.f2911h, 0, i2, 6);
            }
            if (i2 < i4) {
                int i7 = i2 + 1;
                b.A0(i2, i7, i3, iArr, this.g);
                b.B0(objArr, this.f2911h, i2, i7, i3);
            }
        }
        if (i3 != this.f2912i) {
            throw new ConcurrentModificationException();
        }
        this.f2912i = i4;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean add(Object obj) {
        int i2;
        int iA;
        int i3 = this.f2912i;
        if (obj == null) {
            iA = i.a(this, null, 0);
            i2 = 0;
        } else {
            int iHashCode = obj.hashCode();
            i2 = iHashCode;
            iA = i.a(this, obj, iHashCode);
        }
        if (iA >= 0) {
            return false;
        }
        int i4 = ~iA;
        int[] iArr = this.g;
        if (i3 >= iArr.length) {
            int i5 = 8;
            if (i3 >= 8) {
                i5 = (i3 >> 1) + i3;
            } else if (i3 < 4) {
                i5 = 4;
            }
            Object[] objArr = this.f2911h;
            int[] iArr2 = new int[i5];
            this.g = iArr2;
            this.f2911h = new Object[i5];
            if (i3 != this.f2912i) {
                throw new ConcurrentModificationException();
            }
            if (iArr2.length != 0) {
                b.A0(0, 0, iArr.length, iArr, iArr2);
                b.C0(objArr, this.f2911h, 0, objArr.length, 6);
            }
        }
        if (i4 < i3) {
            int[] iArr3 = this.g;
            int i6 = i4 + 1;
            b.A0(i6, i4, i3, iArr3, iArr3);
            Object[] objArr2 = this.f2911h;
            b.B0(objArr2, objArr2, i6, i4, i3);
        }
        int i7 = this.f2912i;
        if (i3 == i7) {
            int[] iArr4 = this.g;
            if (i4 < iArr4.length) {
                iArr4[i4] = i2;
                this.f2911h[i4] = obj;
                this.f2912i = i7 + 1;
                return true;
            }
        }
        throw new ConcurrentModificationException();
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean addAll(Collection collection) {
        c.e(collection, "elements");
        int size = collection.size() + this.f2912i;
        int i2 = this.f2912i;
        int[] iArr = this.g;
        boolean zAdd = false;
        if (iArr.length < size) {
            Object[] objArr = this.f2911h;
            int[] iArr2 = new int[size];
            this.g = iArr2;
            this.f2911h = new Object[size];
            int i3 = this.f2912i;
            if (i3 > 0) {
                b.A0(0, 0, i3, iArr, iArr2);
                b.C0(objArr, this.f2911h, 0, this.f2912i, 6);
            }
        }
        if (this.f2912i != i2) {
            throw new ConcurrentModificationException();
        }
        Iterator it = collection.iterator();
        while (it.hasNext()) {
            zAdd |= add(it.next());
        }
        return zAdd;
    }

    @Override // java.util.Collection, java.util.Set
    public final void clear() {
        if (this.f2912i != 0) {
            this.g = a.f2922a;
            this.f2911h = a.b;
            this.f2912i = 0;
        }
        if (this.f2912i != 0) {
            throw new ConcurrentModificationException();
        }
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean contains(Object obj) {
        return (obj == null ? i.a(this, null, 0) : i.a(this, obj, obj.hashCode())) >= 0;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean containsAll(Collection collection) {
        c.e(collection, "elements");
        Iterator it = collection.iterator();
        while (it.hasNext()) {
            if (!contains(it.next())) {
                return false;
            }
        }
        return true;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if ((obj instanceof Set) && this.f2912i == ((Set) obj).size()) {
            try {
                int i2 = this.f2912i;
                for (int i3 = 0; i3 < i2; i3++) {
                    if (((Set) obj).contains(this.f2911h[i3])) {
                    }
                }
                return true;
            } catch (ClassCastException | NullPointerException unused) {
            }
        }
        return false;
    }

    @Override // java.util.Collection, java.util.Set
    public final int hashCode() {
        int[] iArr = this.g;
        int i2 = this.f2912i;
        int i3 = 0;
        for (int i4 = 0; i4 < i2; i4++) {
            i3 += iArr[i4];
        }
        return i3;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean isEmpty() {
        return this.f2912i <= 0;
    }

    @Override // java.util.Collection, java.lang.Iterable, java.util.Set
    public final Iterator iterator() {
        return new b(this);
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean remove(Object obj) {
        int iA = obj == null ? i.a(this, null, 0) : i.a(this, obj, obj.hashCode());
        if (iA < 0) {
            return false;
        }
        a(iA);
        return true;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean removeAll(Collection collection) {
        c.e(collection, "elements");
        Iterator it = collection.iterator();
        boolean zRemove = false;
        while (it.hasNext()) {
            zRemove |= remove(it.next());
        }
        return zRemove;
    }

    @Override // java.util.Collection, java.util.Set
    public final boolean retainAll(Collection collection) {
        c.e(collection, "elements");
        boolean z2 = false;
        for (int i2 = this.f2912i - 1; -1 < i2; i2--) {
            if (!collection.contains(this.f2911h[i2])) {
                a(i2);
                z2 = true;
            }
        }
        return z2;
    }

    @Override // java.util.Collection, java.util.Set
    public final int size() {
        return this.f2912i;
    }

    @Override // java.util.Collection, java.util.Set
    public final Object[] toArray() {
        Object[] objArr = this.f2911h;
        int i2 = this.f2912i;
        c.e(objArr, "<this>");
        A.a.q(i2, objArr.length);
        Object[] objArrCopyOfRange = Arrays.copyOfRange(objArr, 0, i2);
        c.d(objArrCopyOfRange, "copyOfRange(...)");
        return objArrCopyOfRange;
    }

    public final String toString() {
        if (isEmpty()) {
            return "{}";
        }
        StringBuilder sb = new StringBuilder(this.f2912i * 14);
        sb.append('{');
        int i2 = this.f2912i;
        for (int i3 = 0; i3 < i2; i3++) {
            if (i3 > 0) {
                sb.append(", ");
            }
            Object obj = this.f2911h[i3];
            if (obj != this) {
                sb.append(obj);
            } else {
                sb.append("(this Set)");
            }
        }
        sb.append('}');
        String string = sb.toString();
        c.d(string, "StringBuilder(capacity).…builderAction).toString()");
        return string;
    }

    @Override // java.util.Collection, java.util.Set
    public final Object[] toArray(Object[] objArr) {
        c.e(objArr, "array");
        int i2 = this.f2912i;
        if (objArr.length < i2) {
            objArr = (Object[]) Array.newInstance(objArr.getClass().getComponentType(), i2);
        } else if (objArr.length > i2) {
            objArr[i2] = null;
        }
        b.B0(this.f2911h, objArr, 0, 0, this.f2912i);
        return objArr;
    }
}
