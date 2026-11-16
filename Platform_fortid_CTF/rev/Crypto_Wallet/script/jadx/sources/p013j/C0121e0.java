package p013j;

import android.text.StaticLayout;
import android.text.TextDirectionHeuristic;
import android.text.TextDirectionHeuristics;
import android.widget.TextView;

/* JADX INFO: renamed from: j.e0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public class C0121e0 extends AbstractC0125g0 {
    @Override // p013j.AbstractC0125g0
    public void a(StaticLayout.Builder builder, TextView textView) {
        builder.setTextDirection((TextDirectionHeuristic) C0127h0.e(textView, "getTextDirectionHeuristic", TextDirectionHeuristics.FIRSTSTRONG_LTR));
    }
}
