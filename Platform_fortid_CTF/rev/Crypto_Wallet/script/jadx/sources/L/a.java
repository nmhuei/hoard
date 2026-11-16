package L;

import android.os.Bundle;
import android.text.style.ClickableSpan;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class a extends ClickableSpan {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f481a;
    public final g b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f482c;

    public a(int i2, g gVar, int i3) {
        this.f481a = i2;
        this.b = gVar;
        this.f482c = i3;
    }

    @Override // android.text.style.ClickableSpan
    public final void onClick(View view) {
        Bundle bundle = new Bundle();
        bundle.putInt("ACCESSIBILITY_CLICKABLE_SPAN_ID", this.f481a);
        this.b.f493a.performAction(this.f482c, bundle);
    }
}
