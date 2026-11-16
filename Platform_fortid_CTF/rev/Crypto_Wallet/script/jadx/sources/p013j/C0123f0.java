package p013j;

import android.text.StaticLayout;
import android.widget.TextView;

/* JADX INFO: renamed from: j.f0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0123f0 extends C0121e0 {
    @Override // p013j.C0121e0, p013j.AbstractC0125g0
    public void a(StaticLayout.Builder builder, TextView textView) {
        builder.setTextDirection(textView.getTextDirectionHeuristic());
    }

    @Override // p013j.AbstractC0125g0
    public boolean b(TextView textView) {
        return textView.isHorizontallyScrollable();
    }
}
