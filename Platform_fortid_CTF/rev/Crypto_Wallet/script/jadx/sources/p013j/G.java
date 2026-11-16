package p013j;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.widget.SeekBar;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class G extends SeekBar {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final H f2622a;

    public G(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, R.attr.seekBarStyle);
        R0.a(this, getContext());
        H h2 = new H(this);
        this.f2622a = h2;
        h2.b(attributeSet, R.attr.seekBarStyle);
    }

    @Override // android.widget.AbsSeekBar, android.widget.ProgressBar, android.view.View
    public final void drawableStateChanged() {
        super.drawableStateChanged();
        H h2 = this.f2622a;
        Drawable drawable = h2.f;
        if (drawable == null || !drawable.isStateful()) {
            return;
        }
        G g = h2.f2623e;
        if (drawable.setState(g.getDrawableState())) {
            g.invalidateDrawable(drawable);
        }
    }

    @Override // android.widget.AbsSeekBar, android.widget.ProgressBar, android.view.View
    public final void jumpDrawablesToCurrentState() {
        super.jumpDrawablesToCurrentState();
        Drawable drawable = this.f2622a.f;
        if (drawable != null) {
            drawable.jumpToCurrentState();
        }
    }

    @Override // android.widget.AbsSeekBar, android.widget.ProgressBar, android.view.View
    public final synchronized void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        this.f2622a.g(canvas);
    }
}
