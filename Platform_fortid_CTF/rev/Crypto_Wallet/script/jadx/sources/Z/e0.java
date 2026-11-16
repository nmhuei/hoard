package Z;

import androidx.recyclerview.widget.StaggeredGridLayoutManager;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class e0 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f737a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f738c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f739d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f740e;
    public int[] f;
    public final /* synthetic */ StaggeredGridLayoutManager g;

    public e0(StaggeredGridLayoutManager staggeredGridLayoutManager) {
        this.g = staggeredGridLayoutManager;
        a();
    }

    public final void a() {
        this.f737a = -1;
        this.b = Integer.MIN_VALUE;
        this.f738c = false;
        this.f739d = false;
        this.f740e = false;
        int[] iArr = this.f;
        if (iArr != null) {
            Arrays.fill(iArr, -1);
        }
    }
}
