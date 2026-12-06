package Z;

import android.view.View;
import java.util.List;

/* JADX INFO: renamed from: Z.v, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0054v {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f848a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f849c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f850d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f851e;
    public int f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f852h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f853i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f854j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public List f855k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f856l;

    public final void a(View view) {
        int iB;
        int size = this.f855k.size();
        View view2 = null;
        int i2 = Integer.MAX_VALUE;
        for (int i3 = 0; i3 < size; i3++) {
            View view3 = ((a0) this.f855k.get(i3)).f706a;
            M m2 = (M) view3.getLayoutParams();
            if (view3 != view && !m2.f671a.i() && (iB = (m2.f671a.b() - this.f850d) * this.f851e) >= 0 && iB < i2) {
                view2 = view3;
                if (iB == 0) {
                    break;
                } else {
                    i2 = iB;
                }
            }
        }
        if (view2 == null) {
            this.f850d = -1;
        } else {
            this.f850d = ((M) view2.getLayoutParams()).f671a.b();
        }
    }

    public final View b(S s2) {
        List list = this.f855k;
        if (list == null) {
            View view = s2.i(this.f850d, Long.MAX_VALUE).f706a;
            this.f850d += this.f851e;
            return view;
        }
        int size = list.size();
        for (int i2 = 0; i2 < size; i2++) {
            View view2 = ((a0) this.f855k.get(i2)).f706a;
            M m2 = (M) view2.getLayoutParams();
            if (!m2.f671a.i() && this.f850d == m2.f671a.b()) {
                a(view2);
                return view2;
            }
        }
        return null;
    }
}
