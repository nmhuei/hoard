package Z;

import androidx.recyclerview.widget.RecyclerView;
import java.util.Arrays;

/* JADX INFO: renamed from: Z.o, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0048o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f823a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int[] f824c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f825d;

    public final void a(int i2, int i3) {
        if (i2 < 0) {
            throw new IllegalArgumentException("Layout positions must be non-negative");
        }
        if (i3 < 0) {
            throw new IllegalArgumentException("Pixel distance must be non-negative");
        }
        int i4 = this.f825d;
        int i5 = i4 * 2;
        int[] iArr = this.f824c;
        if (iArr == null) {
            int[] iArr2 = new int[4];
            this.f824c = iArr2;
            Arrays.fill(iArr2, -1);
        } else if (i5 >= iArr.length) {
            int[] iArr3 = new int[i4 * 4];
            this.f824c = iArr3;
            System.arraycopy(iArr, 0, iArr3, 0, iArr.length);
        }
        int[] iArr4 = this.f824c;
        iArr4[i5] = i2;
        iArr4[i5 + 1] = i3;
        this.f825d++;
    }

    public final void b(RecyclerView recyclerView, boolean z2) {
        this.f825d = 0;
        int[] iArr = this.f824c;
        if (iArr != null) {
            Arrays.fill(iArr, -1);
        }
        L l2 = recyclerView.f1558l;
        if (recyclerView.f1556k == null || l2 == null || !l2.f664i) {
            return;
        }
        if (z2) {
            if (!recyclerView.f1545d.f()) {
                l2.i(recyclerView.f1556k.a(), this);
            }
        } else if (!recyclerView.K()) {
            l2.h(this.f823a, this.b, recyclerView.f1544c0, this);
        }
        int i2 = this.f825d;
        if (i2 > l2.f665j) {
            l2.f665j = i2;
            l2.f666k = z2;
            recyclerView.b.k();
        }
    }
}
