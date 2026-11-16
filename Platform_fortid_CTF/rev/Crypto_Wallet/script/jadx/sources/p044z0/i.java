package p044z0;

import C0.d;
import android.text.TextPaint;
import java.lang.ref.WeakReference;
import p035u0.b;
import p035u0.f;

/* JADX INFO: loaded from: classes.dex */
public final class i {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f3574c;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final WeakReference f3576e;
    public d f;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextPaint f3573a = new TextPaint(1);
    public final b b = new b(1, this);

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f3575d = true;

    public i(f fVar) {
        this.f3576e = new WeakReference(null);
        this.f3576e = new WeakReference(fVar);
    }

    public final float a(String str) {
        if (!this.f3575d) {
            return this.f3574c;
        }
        TextPaint textPaint = this.f3573a;
        this.f3574c = str == null ? 0.0f : textPaint.measureText((CharSequence) str, 0, str.length());
        if (str != null) {
            Math.abs(textPaint.getFontMetrics().ascent);
        }
        this.f3575d = false;
        return this.f3574c;
    }
}
