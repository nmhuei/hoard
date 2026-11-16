package p044z0;

import android.text.Layout;
import android.text.StaticLayout;
import android.text.TextDirectionHeuristics;
import android.text.TextPaint;
import android.text.TextUtils;

/* JADX INFO: loaded from: classes.dex */
public final class g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public CharSequence f3565a;
    public final TextPaint b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f3566c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f3567d;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f3571j;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Layout.Alignment f3568e = Layout.Alignment.ALIGN_NORMAL;
    public int f = Integer.MAX_VALUE;
    public float g = 1.0f;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3569h = 1;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f3570i = true;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public TextUtils.TruncateAt f3572k = null;

    public g(CharSequence charSequence, TextPaint textPaint, int i2) {
        this.f3565a = charSequence;
        this.b = textPaint;
        this.f3566c = i2;
        this.f3567d = charSequence.length();
    }

    public final StaticLayout a() {
        if (this.f3565a == null) {
            this.f3565a = "";
        }
        int iMax = Math.max(0, this.f3566c);
        CharSequence charSequenceEllipsize = this.f3565a;
        int i2 = this.f;
        TextPaint textPaint = this.b;
        if (i2 == 1) {
            charSequenceEllipsize = TextUtils.ellipsize(charSequenceEllipsize, textPaint, iMax, this.f3572k);
        }
        int iMin = Math.min(charSequenceEllipsize.length(), this.f3567d);
        this.f3567d = iMin;
        if (this.f3571j && this.f == 1) {
            this.f3568e = Layout.Alignment.ALIGN_OPPOSITE;
        }
        StaticLayout.Builder builderObtain = StaticLayout.Builder.obtain(charSequenceEllipsize, 0, iMin, textPaint, iMax);
        builderObtain.setAlignment(this.f3568e);
        builderObtain.setIncludePad(this.f3570i);
        builderObtain.setTextDirection(this.f3571j ? TextDirectionHeuristics.RTL : TextDirectionHeuristics.LTR);
        TextUtils.TruncateAt truncateAt = this.f3572k;
        if (truncateAt != null) {
            builderObtain.setEllipsize(truncateAt);
        }
        builderObtain.setMaxLines(this.f);
        float f = this.g;
        if (f != 1.0f) {
            builderObtain.setLineSpacing(0.0f, f);
        }
        if (this.f > 1) {
            builderObtain.setHyphenationFrequency(this.f3569h);
        }
        return builderObtain.build();
    }
}
