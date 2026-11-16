package p013j;

import androidx.appcompat.widget.ActionBarOverlayLayout;

/* JADX INFO: renamed from: j.c, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0116c implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2697a;
    public final /* synthetic */ ActionBarOverlayLayout b;

    public /* synthetic */ RunnableC0116c(ActionBarOverlayLayout actionBarOverlayLayout, int i2) {
        this.f2697a = i2;
        this.b = actionBarOverlayLayout;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f2697a) {
            case 0:
                ActionBarOverlayLayout actionBarOverlayLayout = this.b;
                actionBarOverlayLayout.h();
                actionBarOverlayLayout.f1053w = actionBarOverlayLayout.f1036d.animate().translationY(0.0f).setListener(actionBarOverlayLayout.f1054x);
                break;
            default:
                ActionBarOverlayLayout actionBarOverlayLayout2 = this.b;
                actionBarOverlayLayout2.h();
                actionBarOverlayLayout2.f1053w = actionBarOverlayLayout2.f1036d.animate().translationY(-actionBarOverlayLayout2.f1036d.getHeight()).setListener(actionBarOverlayLayout2.f1054x);
                break;
        }
    }
}
