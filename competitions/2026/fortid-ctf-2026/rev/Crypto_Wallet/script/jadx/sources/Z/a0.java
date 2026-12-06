package Z;

import android.util.Log;
import android.view.View;
import androidx.recyclerview.widget.RecyclerView;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class a0 {

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public static final List f705s = Collections.emptyList();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final View f706a;
    public WeakReference b;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f712j;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public RecyclerView f720r;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f707c = -1;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f708d = -1;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public long f709e = -1;
    public int f = -1;
    public int g = -1;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public a0 f710h = null;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public a0 f711i = null;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final ArrayList f713k = null;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final List f714l = null;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f715m = 0;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public S f716n = null;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f717o = false;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f718p = 0;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f719q = -1;

    public a0(View view) {
        if (view == null) {
            throw new IllegalArgumentException("itemView may not be null");
        }
        this.f706a = view;
    }

    public final void a(int i2) {
        this.f712j = i2 | this.f712j;
    }

    public final int b() {
        int i2 = this.g;
        return i2 == -1 ? this.f707c : i2;
    }

    public final List c() {
        ArrayList arrayList;
        return ((this.f712j & 1024) != 0 || (arrayList = this.f713k) == null || arrayList.size() == 0) ? f705s : this.f714l;
    }

    public final boolean d(int i2) {
        return (i2 & this.f712j) != 0;
    }

    public final boolean e() {
        View view = this.f706a;
        return (view.getParent() == null || view.getParent() == this.f720r) ? false : true;
    }

    public final boolean f() {
        return (this.f712j & 1) != 0;
    }

    public final boolean g() {
        return (this.f712j & 4) != 0;
    }

    public final boolean h() {
        if ((this.f712j & 16) == 0) {
            WeakHashMap weakHashMap = K.J.f401a;
            if (!this.f706a.hasTransientState()) {
                return true;
            }
        }
        return false;
    }

    public final boolean i() {
        return (this.f712j & 8) != 0;
    }

    public final boolean j() {
        return this.f716n != null;
    }

    public final boolean k() {
        return (this.f712j & 256) != 0;
    }

    public final boolean l() {
        return (this.f712j & 2) != 0;
    }

    public final void m(int i2, boolean z2) {
        if (this.f708d == -1) {
            this.f708d = this.f707c;
        }
        if (this.g == -1) {
            this.g = this.f707c;
        }
        if (z2) {
            this.g += i2;
        }
        this.f707c += i2;
        View view = this.f706a;
        if (view.getLayoutParams() != null) {
            ((M) view.getLayoutParams()).f672c = true;
        }
    }

    public final void n() {
        this.f712j = 0;
        this.f707c = -1;
        this.f708d = -1;
        this.f709e = -1L;
        this.g = -1;
        this.f715m = 0;
        this.f710h = null;
        this.f711i = null;
        ArrayList arrayList = this.f713k;
        if (arrayList != null) {
            arrayList.clear();
        }
        this.f712j &= -1025;
        this.f718p = 0;
        this.f719q = -1;
        RecyclerView.j(this);
    }

    public final void o(boolean z2) {
        int i2 = this.f715m;
        int i3 = z2 ? i2 - 1 : i2 + 1;
        this.f715m = i3;
        if (i3 < 0) {
            this.f715m = 0;
            Log.e("View", "isRecyclable decremented below 0: unmatched pair of setIsRecyable() calls for " + this);
            return;
        }
        if (!z2 && i3 == 1) {
            this.f712j |= 16;
        } else if (z2 && i3 == 0) {
            this.f712j &= -17;
        }
    }

    public final boolean p() {
        return (this.f712j & 128) != 0;
    }

    public final boolean q() {
        return (this.f712j & 32) != 0;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder((getClass().isAnonymousClass() ? "ViewHolder" : getClass().getSimpleName()) + "{" + Integer.toHexString(hashCode()) + " position=" + this.f707c + " id=" + this.f709e + ", oldPos=" + this.f708d + ", pLpos:" + this.g);
        if (j()) {
            sb.append(" scrap ");
            sb.append(this.f717o ? "[changeScrap]" : "[attachedScrap]");
        }
        if (g()) {
            sb.append(" invalid");
        }
        if (!f()) {
            sb.append(" unbound");
        }
        if ((this.f712j & 2) != 0) {
            sb.append(" update");
        }
        if (i()) {
            sb.append(" removed");
        }
        if (p()) {
            sb.append(" ignored");
        }
        if (k()) {
            sb.append(" tmpDetached");
        }
        if (!h()) {
            sb.append(" not recyclable(" + this.f715m + ")");
        }
        if ((this.f712j & 512) != 0 || g()) {
            sb.append(" undefined adapter position");
        }
        if (this.f706a.getParent() == null) {
            sb.append(" no parent");
        }
        sb.append("}");
        return sb.toString();
    }
}
