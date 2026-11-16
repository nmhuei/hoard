package p013j;

import K.L;
import androidx.appcompat.widget.ActionBarContextView;

/* JADX INFO: renamed from: j.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0112a implements L {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f2690a = false;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ ActionBarContextView f2691c;

    public C0112a(ActionBarContextView actionBarContextView) {
        this.f2691c = actionBarContextView;
    }

    @Override // K.L
    public final void a() {
        if (this.f2690a) {
            return;
        }
        ActionBarContextView actionBarContextView = this.f2691c;
        actionBarContextView.f = null;
        super/*android.view.View*/.setVisibility(this.b);
    }

    @Override // K.L
    public final void b() {
        this.f2690a = true;
    }

    @Override // K.L
    public final void c() {
        super/*android.view.View*/.setVisibility(0);
        this.f2690a = false;
    }
}
