package M0;

import java.lang.reflect.Array;
import java.util.AbstractList;
import java.util.Arrays;
import java.util.Collection;
import java.util.Iterator;
import java.util.List;
import java.util.NoSuchElementException;

/* JADX INFO: loaded from: classes.dex */
public final class a extends AbstractList implements List {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final Object[] f501j = new Object[0];
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Object[] f502h = f501j;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f503i;

    public final void a(int i2, Collection collection) {
        Iterator it = collection.iterator();
        int length = this.f502h.length;
        while (i2 < length && it.hasNext()) {
            this.f502h[i2] = it.next();
            i2++;
        }
        int i3 = this.g;
        for (int i4 = 0; i4 < i3 && it.hasNext(); i4++) {
            this.f502h[i4] = it.next();
        }
        this.f503i = collection.size() + this.f503i;
    }

    @Override // java.util.AbstractList, java.util.List
    public final void add(int i2, Object obj) {
        int length;
        int i3 = this.f503i;
        if (i2 < 0 || i2 > i3) {
            throw new IndexOutOfBoundsException("index: " + i2 + ", size: " + i3);
        }
        if (i2 == i3) {
            addLast(obj);
            return;
        }
        if (i2 == 0) {
            addFirst(obj);
            return;
        }
        g();
        b(this.f503i + 1);
        int iF = f(this.g + i2);
        int i4 = this.f503i;
        if (i2 < ((i4 + 1) >> 1)) {
            if (iF == 0) {
                Object[] objArr = this.f502h;
                T0.c.e(objArr, "<this>");
                iF = objArr.length;
            }
            int i5 = iF - 1;
            int i6 = this.g;
            if (i6 == 0) {
                Object[] objArr2 = this.f502h;
                T0.c.e(objArr2, "<this>");
                length = objArr2.length - 1;
            } else {
                length = i6 - 1;
            }
            int i7 = this.g;
            if (i5 >= i7) {
                Object[] objArr3 = this.f502h;
                objArr3[length] = objArr3[i7];
                b.B0(objArr3, objArr3, i7, i7 + 1, i5 + 1);
            } else {
                Object[] objArr4 = this.f502h;
                b.B0(objArr4, objArr4, i7 - 1, i7, objArr4.length);
                Object[] objArr5 = this.f502h;
                objArr5[objArr5.length - 1] = objArr5[0];
                b.B0(objArr5, objArr5, 0, 1, i5 + 1);
            }
            this.f502h[i5] = obj;
            this.g = length;
        } else {
            int iF2 = f(this.g + i4);
            if (iF < iF2) {
                Object[] objArr6 = this.f502h;
                b.B0(objArr6, objArr6, iF + 1, iF, iF2);
            } else {
                Object[] objArr7 = this.f502h;
                b.B0(objArr7, objArr7, 1, 0, iF2);
                Object[] objArr8 = this.f502h;
                objArr8[0] = objArr8[objArr8.length - 1];
                b.B0(objArr8, objArr8, iF + 1, iF, objArr8.length - 1);
            }
            this.f502h[iF] = obj;
        }
        this.f503i++;
    }

    @Override // java.util.AbstractList, java.util.List
    public final boolean addAll(int i2, Collection collection) {
        T0.c.e(collection, "elements");
        int i3 = this.f503i;
        if (i2 < 0 || i2 > i3) {
            throw new IndexOutOfBoundsException("index: " + i2 + ", size: " + i3);
        }
        if (collection.isEmpty()) {
            return false;
        }
        if (i2 == this.f503i) {
            return addAll(collection);
        }
        g();
        b(collection.size() + this.f503i);
        int iF = f(this.g + this.f503i);
        int iF2 = f(this.g + i2);
        int size = collection.size();
        if (i2 < ((this.f503i + 1) >> 1)) {
            int i4 = this.g;
            int length = i4 - size;
            if (iF2 < i4) {
                Object[] objArr = this.f502h;
                b.B0(objArr, objArr, length, i4, objArr.length);
                if (size >= iF2) {
                    Object[] objArr2 = this.f502h;
                    b.B0(objArr2, objArr2, objArr2.length - size, 0, iF2);
                } else {
                    Object[] objArr3 = this.f502h;
                    b.B0(objArr3, objArr3, objArr3.length - size, 0, size);
                    Object[] objArr4 = this.f502h;
                    b.B0(objArr4, objArr4, 0, size, iF2);
                }
            } else if (length >= 0) {
                Object[] objArr5 = this.f502h;
                b.B0(objArr5, objArr5, length, i4, iF2);
            } else {
                Object[] objArr6 = this.f502h;
                length += objArr6.length;
                int i5 = iF2 - i4;
                int length2 = objArr6.length - length;
                if (length2 >= i5) {
                    b.B0(objArr6, objArr6, length, i4, iF2);
                } else {
                    b.B0(objArr6, objArr6, length, i4, i4 + length2);
                    Object[] objArr7 = this.f502h;
                    b.B0(objArr7, objArr7, 0, this.g + length2, iF2);
                }
            }
            this.g = length;
            a(d(iF2 - size), collection);
        } else {
            int i6 = iF2 + size;
            if (iF2 < iF) {
                int i7 = size + iF;
                Object[] objArr8 = this.f502h;
                if (i7 <= objArr8.length) {
                    b.B0(objArr8, objArr8, i6, iF2, iF);
                } else if (i6 >= objArr8.length) {
                    b.B0(objArr8, objArr8, i6 - objArr8.length, iF2, iF);
                } else {
                    int length3 = iF - (i7 - objArr8.length);
                    b.B0(objArr8, objArr8, 0, length3, iF);
                    Object[] objArr9 = this.f502h;
                    b.B0(objArr9, objArr9, i6, iF2, length3);
                }
            } else {
                Object[] objArr10 = this.f502h;
                b.B0(objArr10, objArr10, size, 0, iF);
                Object[] objArr11 = this.f502h;
                if (i6 >= objArr11.length) {
                    b.B0(objArr11, objArr11, i6 - objArr11.length, iF2, objArr11.length);
                } else {
                    b.B0(objArr11, objArr11, 0, objArr11.length - size, objArr11.length);
                    Object[] objArr12 = this.f502h;
                    b.B0(objArr12, objArr12, i6, iF2, objArr12.length - size);
                }
            }
            a(iF2, collection);
        }
        return true;
    }

    public final void addFirst(Object obj) {
        g();
        b(this.f503i + 1);
        int length = this.g;
        if (length == 0) {
            Object[] objArr = this.f502h;
            T0.c.e(objArr, "<this>");
            length = objArr.length;
        }
        int i2 = length - 1;
        this.g = i2;
        this.f502h[i2] = obj;
        this.f503i++;
    }

    public final void addLast(Object obj) {
        g();
        b(this.f503i + 1);
        this.f502h[f(this.g + this.f503i)] = obj;
        this.f503i++;
    }

    public final void b(int i2) {
        if (i2 < 0) {
            throw new IllegalStateException("Deque is too big.");
        }
        Object[] objArr = this.f502h;
        if (i2 <= objArr.length) {
            return;
        }
        if (objArr == f501j) {
            if (i2 < 10) {
                i2 = 10;
            }
            this.f502h = new Object[i2];
            return;
        }
        int length = objArr.length;
        int i3 = length + (length >> 1);
        if (i3 - i2 < 0) {
            i3 = i2;
        }
        if (i3 - 2147483639 > 0) {
            i3 = i2 > 2147483639 ? Integer.MAX_VALUE : 2147483639;
        }
        Object[] objArr2 = new Object[i3];
        b.B0(objArr, objArr2, 0, this.g, objArr.length);
        Object[] objArr3 = this.f502h;
        int length2 = objArr3.length;
        int i4 = this.g;
        b.B0(objArr3, objArr2, length2 - i4, 0, i4);
        this.g = 0;
        this.f502h = objArr2;
    }

    public final int c(int i2) {
        Object[] objArr = this.f502h;
        T0.c.e(objArr, "<this>");
        if (i2 == objArr.length - 1) {
            return 0;
        }
        return i2 + 1;
    }

    @Override // java.util.AbstractList, java.util.AbstractCollection, java.util.Collection, java.util.List
    public final void clear() {
        if (!isEmpty()) {
            g();
            e(this.g, f(this.g + this.f503i));
        }
        this.g = 0;
        this.f503i = 0;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean contains(Object obj) {
        return indexOf(obj) != -1;
    }

    public final int d(int i2) {
        return i2 < 0 ? i2 + this.f502h.length : i2;
    }

    public final void e(int i2, int i3) {
        if (i2 < i3) {
            Object[] objArr = this.f502h;
            T0.c.e(objArr, "<this>");
            Arrays.fill(objArr, i2, i3, (Object) null);
        } else {
            Object[] objArr2 = this.f502h;
            Arrays.fill(objArr2, i2, objArr2.length, (Object) null);
            Object[] objArr3 = this.f502h;
            T0.c.e(objArr3, "<this>");
            Arrays.fill(objArr3, 0, i3, (Object) null);
        }
    }

    public final int f(int i2) {
        Object[] objArr = this.f502h;
        return i2 >= objArr.length ? i2 - objArr.length : i2;
    }

    public final void g() {
        ((AbstractList) this).modCount++;
    }

    @Override // java.util.AbstractList, java.util.List
    public final Object get(int i2) {
        int i3 = this.f503i;
        if (i2 >= 0 && i2 < i3) {
            return this.f502h[f(this.g + i2)];
        }
        throw new IndexOutOfBoundsException("index: " + i2 + ", size: " + i3);
    }

    @Override // java.util.AbstractList, java.util.List
    public final int indexOf(Object obj) {
        int i2;
        int iF = f(this.g + this.f503i);
        int length = this.g;
        if (length < iF) {
            while (length < iF) {
                if (T0.c.a(obj, this.f502h[length])) {
                    i2 = this.g;
                } else {
                    length++;
                }
            }
            return -1;
        }
        if (length < iF) {
            return -1;
        }
        int length2 = this.f502h.length;
        while (length < length2) {
            if (T0.c.a(obj, this.f502h[length])) {
                i2 = this.g;
            } else {
                length++;
            }
        }
        for (int i3 = 0; i3 < iF; i3++) {
            if (T0.c.a(obj, this.f502h[i3])) {
                length = i3 + this.f502h.length;
                i2 = this.g;
            }
        }
        return -1;
        return length - i2;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean isEmpty() {
        return this.f503i == 0;
    }

    @Override // java.util.AbstractList, java.util.List
    public final int lastIndexOf(Object obj) {
        int length;
        int i2;
        int iF = f(this.g + this.f503i);
        int i3 = this.g;
        if (i3 < iF) {
            length = iF - 1;
            if (i3 <= length) {
                while (!T0.c.a(obj, this.f502h[length])) {
                    if (length != i3) {
                        length--;
                    }
                }
                i2 = this.g;
                return length - i2;
            }
            return -1;
        }
        if (i3 > iF) {
            for (int i4 = iF - 1; -1 < i4; i4--) {
                if (T0.c.a(obj, this.f502h[i4])) {
                    length = i4 + this.f502h.length;
                    i2 = this.g;
                    return length - i2;
                }
            }
            Object[] objArr = this.f502h;
            T0.c.e(objArr, "<this>");
            length = objArr.length - 1;
            int i5 = this.g;
            if (i5 <= length) {
                while (!T0.c.a(obj, this.f502h[length])) {
                    if (length != i5) {
                        length--;
                    }
                }
                i2 = this.g;
                return length - i2;
            }
        }
        return -1;
    }

    @Override // java.util.AbstractList, java.util.List
    public final Object remove(int i2) {
        int i3 = this.f503i;
        if (i2 < 0 || i2 >= i3) {
            throw new IndexOutOfBoundsException("index: " + i2 + ", size: " + i3);
        }
        if (i2 == i3 - 1) {
            return removeLast();
        }
        if (i2 == 0) {
            return removeFirst();
        }
        g();
        int iF = f(this.g + i2);
        Object[] objArr = this.f502h;
        Object obj = objArr[iF];
        int i4 = this.f503i;
        if (i2 < (i4 >> 1)) {
            int i5 = this.g;
            if (iF >= i5) {
                b.B0(objArr, objArr, i5 + 1, i5, iF);
            } else {
                b.B0(objArr, objArr, 1, 0, iF);
                Object[] objArr2 = this.f502h;
                objArr2[0] = objArr2[objArr2.length - 1];
                int i6 = this.g;
                b.B0(objArr2, objArr2, i6 + 1, i6, objArr2.length - 1);
            }
            Object[] objArr3 = this.f502h;
            int i7 = this.g;
            objArr3[i7] = null;
            this.g = c(i7);
        } else {
            int iF2 = f((i4 - 1) + this.g);
            if (iF <= iF2) {
                Object[] objArr4 = this.f502h;
                b.B0(objArr4, objArr4, iF, iF + 1, iF2 + 1);
            } else {
                Object[] objArr5 = this.f502h;
                b.B0(objArr5, objArr5, iF, iF + 1, objArr5.length);
                Object[] objArr6 = this.f502h;
                objArr6[objArr6.length - 1] = objArr6[0];
                b.B0(objArr6, objArr6, 0, 1, iF2 + 1);
            }
            this.f502h[iF2] = null;
        }
        this.f503i--;
        return obj;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean removeAll(Collection collection) {
        int iF;
        T0.c.e(collection, "elements");
        boolean z2 = false;
        z2 = false;
        z2 = false;
        if (!isEmpty() && this.f502h.length != 0) {
            int iF2 = f(this.g + this.f503i);
            int i2 = this.g;
            if (i2 < iF2) {
                iF = i2;
                while (i2 < iF2) {
                    Object obj = this.f502h[i2];
                    if (collection.contains(obj)) {
                        z2 = true;
                    } else {
                        this.f502h[iF] = obj;
                        iF++;
                    }
                    i2++;
                }
                Object[] objArr = this.f502h;
                T0.c.e(objArr, "<this>");
                Arrays.fill(objArr, iF, iF2, (Object) null);
            } else {
                int length = this.f502h.length;
                boolean z3 = false;
                int i3 = i2;
                while (i2 < length) {
                    Object[] objArr2 = this.f502h;
                    Object obj2 = objArr2[i2];
                    objArr2[i2] = null;
                    if (collection.contains(obj2)) {
                        z3 = true;
                    } else {
                        this.f502h[i3] = obj2;
                        i3++;
                    }
                    i2++;
                }
                iF = f(i3);
                for (int i4 = 0; i4 < iF2; i4++) {
                    Object[] objArr3 = this.f502h;
                    Object obj3 = objArr3[i4];
                    objArr3[i4] = null;
                    if (collection.contains(obj3)) {
                        z3 = true;
                    } else {
                        this.f502h[iF] = obj3;
                        iF = c(iF);
                    }
                }
                z2 = z3;
            }
            if (z2) {
                g();
                this.f503i = d(iF - this.g);
            }
        }
        return z2;
    }

    public final Object removeFirst() {
        if (isEmpty()) {
            throw new NoSuchElementException("ArrayDeque is empty.");
        }
        g();
        Object[] objArr = this.f502h;
        int i2 = this.g;
        Object obj = objArr[i2];
        objArr[i2] = null;
        this.g = c(i2);
        this.f503i--;
        return obj;
    }

    public final Object removeLast() {
        if (isEmpty()) {
            throw new NoSuchElementException("ArrayDeque is empty.");
        }
        g();
        int iF = f((this.f503i - 1) + this.g);
        Object[] objArr = this.f502h;
        Object obj = objArr[iF];
        objArr[iF] = null;
        this.f503i--;
        return obj;
    }

    @Override // java.util.AbstractList
    public final void removeRange(int i2, int i3) {
        int i4 = this.f503i;
        if (i2 < 0 || i3 > i4) {
            throw new IndexOutOfBoundsException("fromIndex: " + i2 + ", toIndex: " + i3 + ", size: " + i4);
        }
        if (i2 > i3) {
            throw new IllegalArgumentException("fromIndex: " + i2 + " > toIndex: " + i3);
        }
        int i5 = i3 - i2;
        if (i5 == 0) {
            return;
        }
        if (i5 == i4) {
            clear();
            return;
        }
        if (i5 == 1) {
            remove(i2);
            return;
        }
        g();
        if (i2 < this.f503i - i3) {
            int iF = f((i2 - 1) + this.g);
            int iF2 = f((i3 - 1) + this.g);
            while (i2 > 0) {
                int i6 = iF + 1;
                int iMin = Math.min(i2, Math.min(i6, iF2 + 1));
                Object[] objArr = this.f502h;
                int i7 = iF2 - iMin;
                int i8 = iF - iMin;
                b.B0(objArr, objArr, i7 + 1, i8 + 1, i6);
                iF = d(i8);
                iF2 = d(i7);
                i2 -= iMin;
            }
            int iF3 = f(this.g + i5);
            e(this.g, iF3);
            this.g = iF3;
        } else {
            int iF4 = f(this.g + i3);
            int iF5 = f(this.g + i2);
            int i9 = this.f503i;
            while (true) {
                i9 -= i3;
                if (i9 <= 0) {
                    break;
                }
                Object[] objArr2 = this.f502h;
                i3 = Math.min(i9, Math.min(objArr2.length - iF4, objArr2.length - iF5));
                Object[] objArr3 = this.f502h;
                int i10 = iF4 + i3;
                b.B0(objArr3, objArr3, iF5, iF4, i10);
                iF4 = f(i10);
                iF5 = f(iF5 + i3);
            }
            int iF6 = f(this.g + this.f503i);
            e(d(iF6 - i5), iF6);
        }
        this.f503i -= i5;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean retainAll(Collection collection) {
        int iF;
        T0.c.e(collection, "elements");
        boolean z2 = false;
        z2 = false;
        z2 = false;
        if (!isEmpty() && this.f502h.length != 0) {
            int iF2 = f(this.g + this.f503i);
            int i2 = this.g;
            if (i2 < iF2) {
                iF = i2;
                while (i2 < iF2) {
                    Object obj = this.f502h[i2];
                    if (collection.contains(obj)) {
                        this.f502h[iF] = obj;
                        iF++;
                    } else {
                        z2 = true;
                    }
                    i2++;
                }
                Object[] objArr = this.f502h;
                T0.c.e(objArr, "<this>");
                Arrays.fill(objArr, iF, iF2, (Object) null);
            } else {
                int length = this.f502h.length;
                boolean z3 = false;
                int i3 = i2;
                while (i2 < length) {
                    Object[] objArr2 = this.f502h;
                    Object obj2 = objArr2[i2];
                    objArr2[i2] = null;
                    if (collection.contains(obj2)) {
                        this.f502h[i3] = obj2;
                        i3++;
                    } else {
                        z3 = true;
                    }
                    i2++;
                }
                iF = f(i3);
                for (int i4 = 0; i4 < iF2; i4++) {
                    Object[] objArr3 = this.f502h;
                    Object obj3 = objArr3[i4];
                    objArr3[i4] = null;
                    if (collection.contains(obj3)) {
                        this.f502h[iF] = obj3;
                        iF = c(iF);
                    } else {
                        z3 = true;
                    }
                }
                z2 = z3;
            }
            if (z2) {
                g();
                this.f503i = d(iF - this.g);
            }
        }
        return z2;
    }

    @Override // java.util.AbstractList, java.util.List
    public final Object set(int i2, Object obj) {
        int i3 = this.f503i;
        if (i2 < 0 || i2 >= i3) {
            throw new IndexOutOfBoundsException("index: " + i2 + ", size: " + i3);
        }
        int iF = f(this.g + i2);
        Object[] objArr = this.f502h;
        Object obj2 = objArr[iF];
        objArr[iF] = obj;
        return obj2;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final int size() {
        return this.f503i;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final Object[] toArray() {
        return toArray(new Object[this.f503i]);
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final Object[] toArray(Object[] objArr) {
        T0.c.e(objArr, "array");
        int length = objArr.length;
        int i2 = this.f503i;
        if (length < i2) {
            Object objNewInstance = Array.newInstance(objArr.getClass().getComponentType(), i2);
            T0.c.c(objNewInstance, "null cannot be cast to non-null type kotlin.Array<T of kotlin.collections.ArraysKt__ArraysJVMKt.arrayOfNulls>");
            objArr = (Object[]) objNewInstance;
        }
        int iF = f(this.g + this.f503i);
        int i3 = this.g;
        if (i3 < iF) {
            b.C0(this.f502h, objArr, i3, iF, 2);
        } else if (!isEmpty()) {
            Object[] objArr2 = this.f502h;
            b.B0(objArr2, objArr, 0, this.g, objArr2.length);
            Object[] objArr3 = this.f502h;
            b.B0(objArr3, objArr, objArr3.length - this.g, 0, iF);
        }
        int i4 = this.f503i;
        if (i4 < objArr.length) {
            objArr[i4] = null;
        }
        return objArr;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean remove(Object obj) {
        int iIndexOf = indexOf(obj);
        if (iIndexOf == -1) {
            return false;
        }
        remove(iIndexOf);
        return true;
    }

    @Override // java.util.AbstractList, java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean add(Object obj) {
        addLast(obj);
        return true;
    }

    @Override // java.util.AbstractCollection, java.util.Collection, java.util.List
    public final boolean addAll(Collection collection) {
        T0.c.e(collection, "elements");
        if (collection.isEmpty()) {
            return false;
        }
        g();
        b(collection.size() + this.f503i);
        a(f(this.g + this.f503i), collection);
        return true;
    }
}
