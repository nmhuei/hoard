package Z;

import android.util.Log;
import android.view.animation.BaseInterpolator;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class V {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f684a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f685c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f686d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public BaseInterpolator f687e;
    public boolean f;
    public int g;

    public final void a(RecyclerView recyclerView) {
        int i2 = this.f686d;
        if (i2 >= 0) {
            this.f686d = -1;
            recyclerView.M(i2);
            this.f = false;
            return;
        }
        if (!this.f) {
            this.g = 0;
            return;
        }
        BaseInterpolator baseInterpolator = this.f687e;
        if (baseInterpolator != null && this.f685c < 1) {
            throw new IllegalStateException("If you provide an interpolator, you must set a positive duration");
        }
        int i3 = this.f685c;
        if (i3 < 1) {
            throw new IllegalStateException("Scroll duration must be a positive number");
        }
        recyclerView.f1539W.b(this.f684a, this.b, i3, baseInterpolator);
        int i4 = this.g + 1;
        this.g = i4;
        if (i4 > 10) {
            Log.e("RecyclerView", "Smooth Scroll action is being updated too frequently. Make sure you are not changing it unless necessary");
        }
        this.f = false;
    }
}
