package F0;

import android.graphics.RectF;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class h implements c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final float f124a;

    public h(float f) {
        this.f124a = f;
    }

    @Override // F0.c
    public final float a(RectF rectF) {
        return Math.min(rectF.width(), rectF.height()) * this.f124a;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        return (obj instanceof h) && this.f124a == ((h) obj).f124a;
    }

    public final int hashCode() {
        return Arrays.hashCode(new Object[]{Float.valueOf(this.f124a)});
    }
}
