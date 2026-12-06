package p011i;

import android.view.CollapsibleActionView;
import android.view.View;
import android.widget.FrameLayout;
import p009h.b;

/* JADX INFO: loaded from: classes.dex */
public final class q extends FrameLayout implements b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final CollapsibleActionView f2560a;

    /* JADX WARN: Multi-variable type inference failed */
    public q(View view) {
        super(view.getContext());
        this.f2560a = (CollapsibleActionView) view;
        addView(view);
    }
}
