package p013j;

import android.view.ViewTreeObserver;
import android.widget.PopupWindow;
import p011i.ViewTreeObserverOnGlobalLayoutListenerC0110d;

/* JADX INFO: loaded from: classes.dex */
public final class M implements PopupWindow.OnDismissListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ ViewTreeObserverOnGlobalLayoutListenerC0110d f2639a;
    public final /* synthetic */ N b;

    public M(N n2, ViewTreeObserverOnGlobalLayoutListenerC0110d viewTreeObserverOnGlobalLayoutListenerC0110d) {
        this.b = n2;
        this.f2639a = viewTreeObserverOnGlobalLayoutListenerC0110d;
    }

    @Override // android.widget.PopupWindow.OnDismissListener
    public final void onDismiss() {
        ViewTreeObserver viewTreeObserver = this.b.f2648G.getViewTreeObserver();
        if (viewTreeObserver != null) {
            viewTreeObserver.removeGlobalOnLayoutListener(this.f2639a);
        }
    }
}
