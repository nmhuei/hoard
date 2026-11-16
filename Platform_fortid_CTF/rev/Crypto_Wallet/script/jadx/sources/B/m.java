package B;

import android.view.View;
import com.google.android.material.sidesheet.SideSheetBehavior;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class m implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f30a;
    public final /* synthetic */ int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Object f31c;

    public /* synthetic */ m(Object obj, int i2, int i3) {
        this.f30a = i3;
        this.f31c = obj;
        this.b = i2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f30a) {
            case 0:
                ((b) this.f31c).g(this.b);
                break;
            default:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f31c;
                View view = (View) sideSheetBehavior.f1857p.get();
                if (view != null) {
                    sideSheetBehavior.t(view, this.b, false);
                }
                break;
        }
    }
}
