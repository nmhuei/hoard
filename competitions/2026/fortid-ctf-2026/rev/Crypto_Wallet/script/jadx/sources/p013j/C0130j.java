package p013j;

import android.content.Context;
import android.graphics.drawable.Drawable;
import com.fortid.cryptowallet.R;
import p011i.C0108b;

/* JADX INFO: renamed from: j.j, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0130j extends C0161z implements InterfaceC0134l {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ C0132k f2734d;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0130j(C0132k c0132k, Context context) {
        super(context, null, R.attr.actionOverflowButtonStyle);
        this.f2734d = c0132k;
        setClickable(true);
        setFocusable(true);
        setVisibility(0);
        setEnabled(true);
        e1.a(this, getContentDescription());
        setOnTouchListener(new C0108b(this, this));
    }

    @Override // p013j.InterfaceC0134l
    public final boolean a() {
        return false;
    }

    @Override // p013j.InterfaceC0134l
    public final boolean b() {
        return false;
    }

    @Override // android.view.View
    public final boolean performClick() {
        if (super.performClick()) {
            return true;
        }
        playSoundEffect(0);
        this.f2734d.l();
        return true;
    }

    @Override // android.widget.ImageView
    public final boolean setFrame(int i2, int i3, int i4, int i5) {
        boolean frame = super.setFrame(i2, i3, i4, i5);
        Drawable drawable = getDrawable();
        Drawable background = getBackground();
        if (drawable != null && background != null) {
            int width = getWidth();
            int height = getHeight();
            int iMax = Math.max(width, height) / 2;
            int paddingLeft = (width + (getPaddingLeft() - getPaddingRight())) / 2;
            int paddingTop = (height + (getPaddingTop() - getPaddingBottom())) / 2;
            background.setHotspotBounds(paddingLeft - iMax, paddingTop - iMax, paddingLeft + iMax, paddingTop + iMax);
        }
        return frame;
    }
}
