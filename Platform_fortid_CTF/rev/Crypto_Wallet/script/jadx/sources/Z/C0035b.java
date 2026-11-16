package Z;

import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;

/* JADX INFO: renamed from: Z.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0035b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final C f723d;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final J.b f721a = new J.b(30);
    public final ArrayList b = new ArrayList();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ArrayList f722c = new ArrayList();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final C.g f724e = new C.g(13, this);

    public C0035b(C c2) {
        this.f723d = c2;
    }

    public final boolean a(int i2) {
        ArrayList arrayList = this.f722c;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            C0034a c0034a = (C0034a) arrayList.get(i3);
            int i4 = c0034a.f703a;
            if (i4 == 8) {
                if (e(c0034a.f704c, i3 + 1) == i2) {
                    return true;
                }
            } else if (i4 == 1) {
                int i5 = c0034a.b;
                int i6 = c0034a.f704c + i5;
                while (i5 < i6) {
                    if (e(i5, i3 + 1) == i2) {
                        return true;
                    }
                    i5++;
                }
            } else {
                continue;
            }
        }
        return false;
    }

    public final void b() {
        ArrayList arrayList = this.f722c;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            this.f723d.a((C0034a) arrayList.get(i2));
        }
        i(arrayList);
        ArrayList arrayList2 = this.b;
        int size2 = arrayList2.size();
        for (int i3 = 0; i3 < size2; i3++) {
            C0034a c0034a = (C0034a) arrayList2.get(i3);
            int i4 = c0034a.f703a;
            C c2 = this.f723d;
            if (i4 == 1) {
                c2.a(c0034a);
                c2.d(c0034a.b, c0034a.f704c);
            } else if (i4 == 2) {
                c2.a(c0034a);
                int i5 = c0034a.b;
                int i6 = c0034a.f704c;
                RecyclerView recyclerView = c2.f649a;
                recyclerView.O(i5, i6, true);
                recyclerView.f1549f0 = true;
                recyclerView.f1544c0.f689c += i6;
            } else if (i4 == 4) {
                c2.a(c0034a);
                c2.c(c0034a.b, c0034a.f704c);
            } else if (i4 == 8) {
                c2.a(c0034a);
                c2.e(c0034a.b, c0034a.f704c);
            }
        }
        i(arrayList2);
    }

    public final void c(C0034a c0034a) {
        int i2;
        J.b bVar;
        int i3 = c0034a.f703a;
        if (i3 == 1 || i3 == 8) {
            throw new IllegalArgumentException("should not dispatch add or move for pre layout");
        }
        int iJ = j(c0034a.b, i3);
        int i4 = c0034a.b;
        int i5 = c0034a.f703a;
        if (i5 == 2) {
            i2 = 0;
        } else {
            if (i5 != 4) {
                throw new IllegalArgumentException("op should be remove or update." + c0034a);
            }
            i2 = 1;
        }
        int i6 = 1;
        int i7 = 1;
        while (true) {
            int i8 = c0034a.f704c;
            bVar = this.f721a;
            if (i6 >= i8) {
                break;
            }
            int iJ2 = j((i2 * i6) + c0034a.b, c0034a.f703a);
            int i9 = c0034a.f703a;
            if (i9 == 2 ? iJ2 != iJ : !(i9 == 4 && iJ2 == iJ + 1)) {
                C0034a c0034aG = g(i9, iJ, i7);
                d(c0034aG, i4);
                bVar.c(c0034aG);
                if (c0034a.f703a == 4) {
                    i4 += i7;
                }
                i7 = 1;
                iJ = iJ2;
            } else {
                i7++;
            }
            i6++;
        }
        bVar.c(c0034a);
        if (i7 > 0) {
            C0034a c0034aG2 = g(c0034a.f703a, iJ, i7);
            d(c0034aG2, i4);
            bVar.c(c0034aG2);
        }
    }

    public final void d(C0034a c0034a, int i2) {
        C c2 = this.f723d;
        c2.a(c0034a);
        int i3 = c0034a.f703a;
        if (i3 != 2) {
            if (i3 != 4) {
                throw new IllegalArgumentException("only remove and update ops can be dispatched in first pass");
            }
            c2.c(i2, c0034a.f704c);
        } else {
            int i4 = c0034a.f704c;
            RecyclerView recyclerView = c2.f649a;
            recyclerView.O(i2, i4, true);
            recyclerView.f1549f0 = true;
            recyclerView.f1544c0.f689c += i4;
        }
    }

    public final int e(int i2, int i3) {
        ArrayList arrayList = this.f722c;
        int size = arrayList.size();
        while (i3 < size) {
            C0034a c0034a = (C0034a) arrayList.get(i3);
            int i4 = c0034a.f703a;
            if (i4 == 8) {
                int i5 = c0034a.b;
                if (i5 == i2) {
                    i2 = c0034a.f704c;
                } else {
                    if (i5 < i2) {
                        i2--;
                    }
                    if (c0034a.f704c <= i2) {
                        i2++;
                    }
                }
            } else {
                int i6 = c0034a.b;
                if (i6 > i2) {
                    continue;
                } else if (i4 == 2) {
                    int i7 = c0034a.f704c;
                    if (i2 < i6 + i7) {
                        return -1;
                    }
                    i2 -= i7;
                } else if (i4 == 1) {
                    i2 += c0034a.f704c;
                }
            }
            i3++;
        }
        return i2;
    }

    public final boolean f() {
        return this.b.size() > 0;
    }

    public final C0034a g(int i2, int i3, int i4) {
        C0034a c0034a = (C0034a) this.f721a.a();
        if (c0034a != null) {
            c0034a.f703a = i2;
            c0034a.b = i3;
            c0034a.f704c = i4;
            return c0034a;
        }
        C0034a c0034a2 = new C0034a();
        c0034a2.f703a = i2;
        c0034a2.b = i3;
        c0034a2.f704c = i4;
        return c0034a2;
    }

    public final void h(C0034a c0034a) {
        this.f722c.add(c0034a);
        int i2 = c0034a.f703a;
        C c2 = this.f723d;
        if (i2 == 1) {
            c2.d(c0034a.b, c0034a.f704c);
            return;
        }
        if (i2 == 2) {
            int i3 = c0034a.b;
            int i4 = c0034a.f704c;
            RecyclerView recyclerView = c2.f649a;
            recyclerView.O(i3, i4, false);
            recyclerView.f1549f0 = true;
            return;
        }
        if (i2 == 4) {
            c2.c(c0034a.b, c0034a.f704c);
        } else if (i2 == 8) {
            c2.e(c0034a.b, c0034a.f704c);
        } else {
            throw new IllegalArgumentException("Unknown update op type for " + c0034a);
        }
    }

    public final void i(ArrayList arrayList) {
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            C0034a c0034a = (C0034a) arrayList.get(i2);
            c0034a.getClass();
            this.f721a.c(c0034a);
        }
        arrayList.clear();
    }

    public final int j(int i2, int i3) {
        int i4;
        int i5;
        ArrayList arrayList = this.f722c;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            C0034a c0034a = (C0034a) arrayList.get(size);
            int i6 = c0034a.f703a;
            if (i6 == 8) {
                int i7 = c0034a.b;
                int i8 = c0034a.f704c;
                if (i7 < i8) {
                    i5 = i7;
                    i4 = i8;
                } else {
                    i4 = i7;
                    i5 = i8;
                }
                if (i2 < i5 || i2 > i4) {
                    if (i2 < i7) {
                        if (i3 == 1) {
                            c0034a.b = i7 + 1;
                            c0034a.f704c = i8 + 1;
                        } else if (i3 == 2) {
                            c0034a.b = i7 - 1;
                            c0034a.f704c = i8 - 1;
                        }
                    }
                } else if (i5 == i7) {
                    if (i3 == 1) {
                        c0034a.f704c = i8 + 1;
                    } else if (i3 == 2) {
                        c0034a.f704c = i8 - 1;
                    }
                    i2++;
                } else {
                    if (i3 == 1) {
                        c0034a.b = i7 + 1;
                    } else if (i3 == 2) {
                        c0034a.b = i7 - 1;
                    }
                    i2--;
                }
            } else {
                int i9 = c0034a.b;
                if (i9 <= i2) {
                    if (i6 == 1) {
                        i2 -= c0034a.f704c;
                    } else if (i6 == 2) {
                        i2 += c0034a.f704c;
                    }
                } else if (i3 == 1) {
                    c0034a.b = i9 + 1;
                } else if (i3 == 2) {
                    c0034a.b = i9 - 1;
                }
            }
        }
        for (int size2 = arrayList.size() - 1; size2 >= 0; size2--) {
            C0034a c0034a2 = (C0034a) arrayList.get(size2);
            int i10 = c0034a2.f703a;
            J.b bVar = this.f721a;
            if (i10 == 8) {
                int i11 = c0034a2.f704c;
                if (i11 == c0034a2.b || i11 < 0) {
                    arrayList.remove(size2);
                    bVar.c(c0034a2);
                }
            } else if (c0034a2.f704c <= 0) {
                arrayList.remove(size2);
                bVar.c(c0034a2);
            }
        }
        return i2;
    }
}
