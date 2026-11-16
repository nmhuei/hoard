package p013j;

import android.graphics.Typeface;
import android.view.View;
import android.widget.TextView;
import com.google.android.material.bottomsheet.BottomSheetBehavior;

/* JADX INFO: loaded from: classes.dex */
public final class U implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2672a = 0;
    public final /* synthetic */ int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ View f2673c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ Object f2674d;

    public U(TextView textView, Typeface typeface, int i2) {
        this.f2673c = textView;
        this.f2674d = typeface;
        this.b = i2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f2672a) {
            case 0:
                ((TextView) this.f2673c).setTypeface((Typeface) this.f2674d, this.b);
                break;
            default:
                ((BottomSheetBehavior) this.f2674d).E(this.f2673c, this.b, false);
                break;
        }
    }

    public U(BottomSheetBehavior bottomSheetBehavior, View view, int i2) {
        this.f2674d = bottomSheetBehavior;
        this.f2673c = view;
        this.b = i2;
    }
}
