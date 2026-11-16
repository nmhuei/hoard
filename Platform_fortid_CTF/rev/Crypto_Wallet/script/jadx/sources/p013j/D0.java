package p013j;

import android.os.Handler;
import android.widget.AbsListView;

/* JADX INFO: loaded from: classes.dex */
public final class D0 implements AbsListView.OnScrollListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ F0 f2594a;

    public D0(F0 f2) {
        this.f2594a = f2;
    }

    @Override // android.widget.AbsListView.OnScrollListener
    public final void onScroll(AbsListView absListView, int i2, int i3, int i4) {
    }

    @Override // android.widget.AbsListView.OnScrollListener
    public final void onScrollStateChanged(AbsListView absListView, int i2) {
        if (i2 == 1) {
            F0 f2 = this.f2594a;
            if (f2.f2621z.getInputMethodMode() == 2 || f2.f2621z.getContentView() == null) {
                return;
            }
            Handler handler = f2.f2617v;
            B0 b2 = f2.f2613r;
            handler.removeCallbacks(b2);
            b2.run();
        }
    }
}
