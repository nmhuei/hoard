package p013j;

import B.b;
import android.graphics.Typeface;
import android.os.Build;
import android.widget.TextView;
import java.lang.ref.WeakReference;

/* JADX INFO: loaded from: classes.dex */
public final class T extends b {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ int f2665h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final /* synthetic */ int f2666i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final /* synthetic */ WeakReference f2667j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ Y f2668k;

    public T(Y y2, int i2, int i3, WeakReference weakReference) {
        this.f2668k = y2;
        this.f2665h = i2;
        this.f2666i = i3;
        this.f2667j = weakReference;
    }

    @Override // B.b
    public final void g(int i2) {
    }

    @Override // B.b
    public final void h(Typeface typeface) {
        int i2;
        if (Build.VERSION.SDK_INT >= 28 && (i2 = this.f2665h) != -1) {
            typeface = X.a(typeface, i2, (this.f2666i & 2) != 0);
        }
        Y y2 = this.f2668k;
        if (y2.f2686m) {
            y2.f2685l = typeface;
            TextView textView = (TextView) this.f2667j.get();
            if (textView != null) {
                if (textView.isAttachedToWindow()) {
                    textView.post(new U(textView, typeface, y2.f2683j));
                } else {
                    textView.setTypeface(typeface, y2.f2683j);
                }
            }
        }
    }
}
