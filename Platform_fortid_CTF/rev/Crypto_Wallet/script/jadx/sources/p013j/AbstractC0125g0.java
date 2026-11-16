package p013j;

import android.text.StaticLayout;
import android.widget.TextView;

/* JADX INFO: renamed from: j.g0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractC0125g0 {
    public abstract void a(StaticLayout.Builder builder, TextView textView);

    public boolean b(TextView textView) {
        return ((Boolean) C0127h0.e(textView, "getHorizontallyScrolling", Boolean.FALSE)).booleanValue();
    }
}
