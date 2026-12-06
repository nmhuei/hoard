package Z;

import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: renamed from: Z.k, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0044k extends O {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ C0046m f790a;

    public C0044k(C0046m c0046m) {
        this.f790a = c0046m;
    }

    @Override // Z.O
    public final void b(RecyclerView recyclerView, int i2, int i3) {
        int iComputeHorizontalScrollOffset = recyclerView.computeHorizontalScrollOffset();
        int iComputeVerticalScrollOffset = recyclerView.computeVerticalScrollOffset();
        C0046m c0046m = this.f790a;
        int iComputeVerticalScrollRange = c0046m.f814s.computeVerticalScrollRange();
        int i4 = c0046m.f813r;
        int i5 = iComputeVerticalScrollRange - i4;
        int i6 = c0046m.f799a;
        c0046m.f815t = i5 > 0 && i4 >= i6;
        int iComputeHorizontalScrollRange = c0046m.f814s.computeHorizontalScrollRange();
        int i7 = c0046m.f812q;
        boolean z2 = iComputeHorizontalScrollRange - i7 > 0 && i7 >= i6;
        c0046m.f816u = z2;
        boolean z3 = c0046m.f815t;
        if (!z3 && !z2) {
            if (c0046m.f817v != 0) {
                c0046m.f(0);
                return;
            }
            return;
        }
        if (z3) {
            float f = i4;
            c0046m.f807l = (int) ((((f / 2.0f) + iComputeVerticalScrollOffset) * f) / iComputeVerticalScrollRange);
            c0046m.f806k = Math.min(i4, (i4 * i4) / iComputeVerticalScrollRange);
        }
        if (c0046m.f816u) {
            float f2 = iComputeHorizontalScrollOffset;
            float f3 = i7;
            c0046m.f810o = (int) ((((f3 / 2.0f) + f2) * f3) / iComputeHorizontalScrollRange);
            c0046m.f809n = Math.min(i7, (i7 * i7) / iComputeHorizontalScrollRange);
        }
        int i8 = c0046m.f817v;
        if (i8 == 0 || i8 == 1) {
            c0046m.f(1);
        }
    }
}
