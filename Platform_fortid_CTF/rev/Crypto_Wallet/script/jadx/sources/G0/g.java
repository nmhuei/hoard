package G0;

import I0.E;
import K.J;
import android.view.View;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import com.google.android.material.sidesheet.SideSheetBehavior;
import java.lang.ref.WeakReference;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f182a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f183c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Runnable f184d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ p039x.a f185e;

    public g(SideSheetBehavior sideSheetBehavior) {
        this.f182a = 0;
        this.f185e = sideSheetBehavior;
        this.f184d = new f(0, this);
    }

    public final void a(int i2) {
        Runnable runnable = this.f184d;
        p039x.a aVar = this.f185e;
        switch (this.f182a) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) aVar;
                WeakReference weakReference = sideSheetBehavior.f1857p;
                if (weakReference != null && weakReference.get() != null) {
                    this.b = i2;
                    if (!this.f183c) {
                        WeakHashMap weakHashMap = J.f401a;
                        ((View) sideSheetBehavior.f1857p.get()).postOnAnimation((f) runnable);
                        this.f183c = true;
                    }
                    break;
                }
                break;
            default:
                BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) aVar;
                WeakReference weakReference2 = bottomSheetBehavior.f1672U;
                if (weakReference2 != null && weakReference2.get() != null) {
                    this.b = i2;
                    if (!this.f183c) {
                        WeakHashMap weakHashMap2 = J.f401a;
                        ((View) bottomSheetBehavior.f1672U.get()).postOnAnimation((E) runnable);
                        this.f183c = true;
                    }
                    break;
                }
                break;
        }
    }

    public g(BottomSheetBehavior bottomSheetBehavior) {
        this.f182a = 1;
        this.f185e = bottomSheetBehavior;
        this.f184d = new E(13, this);
    }
}
