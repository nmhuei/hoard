package I0;

import K.C0018j;
import K.J;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.text.TextUtils;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import com.fortid.cryptowallet.R;
import com.google.android.material.internal.CheckableImageButton;
import com.google.android.material.textfield.TextInputLayout;
import java.util.WeakHashMap;
import p013j.C0117c0;

/* JADX INFO: loaded from: classes.dex */
public final class B extends LinearLayout {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextInputLayout f280a;
    public final C0117c0 b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public CharSequence f281c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final CheckableImageButton f282d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public ColorStateList f283e;
    public PorterDuff.Mode f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ImageView.ScaleType f284h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public View.OnLongClickListener f285i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f286j;

    public B(TextInputLayout textInputLayout, C0018j c0018j) {
        CharSequence text;
        super(textInputLayout.getContext());
        this.f280a = textInputLayout;
        setVisibility(8);
        setOrientation(0);
        setLayoutParams(new FrameLayout.LayoutParams(-2, -1, 8388611));
        CheckableImageButton checkableImageButton = (CheckableImageButton) LayoutInflater.from(getContext()).inflate(R.layout.design_text_input_start_icon, (ViewGroup) this, false);
        this.f282d = checkableImageButton;
        C0117c0 c0117c0 = new C0117c0(getContext(), null);
        this.b = c0117c0;
        if (A.a.X(getContext())) {
            ((ViewGroup.MarginLayoutParams) checkableImageButton.getLayoutParams()).setMarginEnd(0);
        }
        View.OnLongClickListener onLongClickListener = this.f285i;
        checkableImageButton.setOnClickListener(null);
        A.a.r0(checkableImageButton, onLongClickListener);
        this.f285i = null;
        checkableImageButton.setOnLongClickListener(null);
        A.a.r0(checkableImageButton, null);
        TypedArray typedArray = (TypedArray) c0018j.f460c;
        if (typedArray.hasValue(69)) {
            this.f283e = A.a.E(getContext(), c0018j, 69);
        }
        if (typedArray.hasValue(70)) {
            this.f = p044z0.k.g(typedArray.getInt(70, -1), null);
        }
        if (typedArray.hasValue(66)) {
            b(c0018j.h(66));
            if (typedArray.hasValue(65) && checkableImageButton.getContentDescription() != (text = typedArray.getText(65))) {
                checkableImageButton.setContentDescription(text);
            }
            checkableImageButton.setCheckable(typedArray.getBoolean(64, true));
        }
        int dimensionPixelSize = typedArray.getDimensionPixelSize(67, getResources().getDimensionPixelSize(R.dimen.mtrl_min_touch_target_size));
        if (dimensionPixelSize < 0) {
            throw new IllegalArgumentException("startIconSize cannot be less than 0");
        }
        if (dimensionPixelSize != this.g) {
            this.g = dimensionPixelSize;
            checkableImageButton.setMinimumWidth(dimensionPixelSize);
            checkableImageButton.setMinimumHeight(dimensionPixelSize);
        }
        if (typedArray.hasValue(68)) {
            ImageView.ScaleType scaleTypeO = A.a.o(typedArray.getInt(68, -1));
            this.f284h = scaleTypeO;
            checkableImageButton.setScaleType(scaleTypeO);
        }
        c0117c0.setVisibility(8);
        c0117c0.setId(R.id.textinput_prefix_text);
        c0117c0.setLayoutParams(new LinearLayout.LayoutParams(-2, -2));
        WeakHashMap weakHashMap = J.f401a;
        c0117c0.setAccessibilityLiveRegion(1);
        c0117c0.setTextAppearance(typedArray.getResourceId(60, 0));
        if (typedArray.hasValue(61)) {
            c0117c0.setTextColor(c0018j.g(61));
        }
        CharSequence text2 = typedArray.getText(59);
        this.f281c = TextUtils.isEmpty(text2) ? null : text2;
        c0117c0.setText(text2);
        e();
        addView(checkableImageButton);
        addView(c0117c0);
    }

    public final int a() {
        int marginEnd;
        CheckableImageButton checkableImageButton = this.f282d;
        if (checkableImageButton.getVisibility() == 0) {
            marginEnd = ((ViewGroup.MarginLayoutParams) checkableImageButton.getLayoutParams()).getMarginEnd() + checkableImageButton.getMeasuredWidth();
        } else {
            marginEnd = 0;
        }
        WeakHashMap weakHashMap = J.f401a;
        return this.b.getPaddingStart() + getPaddingStart() + marginEnd;
    }

    public final void b(Drawable drawable) {
        CheckableImageButton checkableImageButton = this.f282d;
        checkableImageButton.setImageDrawable(drawable);
        if (drawable != null) {
            ColorStateList colorStateList = this.f283e;
            PorterDuff.Mode mode = this.f;
            TextInputLayout textInputLayout = this.f280a;
            A.a.d(textInputLayout, checkableImageButton, colorStateList, mode);
            c(true);
            A.a.i0(textInputLayout, checkableImageButton, this.f283e);
            return;
        }
        c(false);
        View.OnLongClickListener onLongClickListener = this.f285i;
        checkableImageButton.setOnClickListener(null);
        A.a.r0(checkableImageButton, onLongClickListener);
        this.f285i = null;
        checkableImageButton.setOnLongClickListener(null);
        A.a.r0(checkableImageButton, null);
        if (checkableImageButton.getContentDescription() != null) {
            checkableImageButton.setContentDescription(null);
        }
    }

    public final void c(boolean z2) {
        CheckableImageButton checkableImageButton = this.f282d;
        if ((checkableImageButton.getVisibility() == 0) != z2) {
            checkableImageButton.setVisibility(z2 ? 0 : 8);
            d();
            e();
        }
    }

    public final void d() {
        int paddingStart;
        EditText editText = this.f280a.f1898d;
        if (editText == null) {
            return;
        }
        if (this.f282d.getVisibility() == 0) {
            paddingStart = 0;
        } else {
            WeakHashMap weakHashMap = J.f401a;
            paddingStart = editText.getPaddingStart();
        }
        int compoundPaddingTop = editText.getCompoundPaddingTop();
        int dimensionPixelSize = getContext().getResources().getDimensionPixelSize(R.dimen.material_input_text_to_prefix_suffix_padding);
        int compoundPaddingBottom = editText.getCompoundPaddingBottom();
        WeakHashMap weakHashMap2 = J.f401a;
        this.b.setPaddingRelative(paddingStart, compoundPaddingTop, dimensionPixelSize, compoundPaddingBottom);
    }

    public final void e() {
        int i2 = (this.f281c == null || this.f286j) ? 8 : 0;
        setVisibility((this.f282d.getVisibility() == 0 || i2 == 0) ? 0 : 8);
        this.b.setVisibility(i2);
        this.f280a.q();
    }

    @Override // android.widget.LinearLayout, android.view.View
    public final void onMeasure(int i2, int i3) {
        super.onMeasure(i2, i3);
        d();
    }
}
