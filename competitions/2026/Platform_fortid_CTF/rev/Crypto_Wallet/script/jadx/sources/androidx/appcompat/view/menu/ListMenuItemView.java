package androidx.appcompat.view.menu;

import K.C0018j;
import android.content.Context;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewGroup;
import android.widget.AbsListView;
import android.widget.CheckBox;
import android.widget.CompoundButton;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.RadioButton;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import p004d.a;
import p011i.m;
import p011i.o;
import p011i.z;

/* JADX INFO: loaded from: classes.dex */
public class ListMenuItemView extends LinearLayout implements z, AbsListView.SelectionBoundsAdjuster {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public o f992a;
    public ImageView b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public RadioButton f993c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public TextView f994d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public CheckBox f995e;
    public TextView f;
    public ImageView g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ImageView f996h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public LinearLayout f997i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Drawable f998j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f999k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final Context f1000l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f1001m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final Drawable f1002n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final boolean f1003o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public LayoutInflater f1004p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f1005q;

    public ListMenuItemView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        C0018j c0018jQ = C0018j.q(getContext(), attributeSet, a.f1991r, R.attr.listMenuViewStyle);
        this.f998j = c0018jQ.h(5);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        this.f999k = typedArray.getResourceId(1, -1);
        this.f1001m = typedArray.getBoolean(7, false);
        this.f1000l = context;
        this.f1002n = c0018jQ.h(8);
        TypedArray typedArrayObtainStyledAttributes = context.getTheme().obtainStyledAttributes(null, new int[]{android.R.attr.divider}, R.attr.dropDownListViewStyle, 0);
        this.f1003o = typedArrayObtainStyledAttributes.hasValue(0);
        c0018jQ.s();
        typedArrayObtainStyledAttributes.recycle();
    }

    private LayoutInflater getInflater() {
        if (this.f1004p == null) {
            this.f1004p = LayoutInflater.from(getContext());
        }
        return this.f1004p;
    }

    private void setSubMenuArrowVisible(boolean z2) {
        ImageView imageView = this.g;
        if (imageView != null) {
            imageView.setVisibility(z2 ? 0 : 8);
        }
    }

    @Override // android.widget.AbsListView.SelectionBoundsAdjuster
    public final void adjustListItemSelectionBounds(Rect rect) {
        ImageView imageView = this.f996h;
        if (imageView == null || imageView.getVisibility() != 0) {
            return;
        }
        LinearLayout.LayoutParams layoutParams = (LinearLayout.LayoutParams) this.f996h.getLayoutParams();
        rect.top = this.f996h.getHeight() + layoutParams.topMargin + layoutParams.bottomMargin + rect.top;
    }

    /* JADX WARN: Code duplicated, block: B:14:0x0037  */
    /* JADX WARN: Code duplicated, block: B:25:0x005a  */
    /* JADX WARN: Code duplicated, block: B:28:0x005e  */
    @Override // p011i.z
    public final void c(o oVar) {
        boolean z2;
        int i2;
        String string;
        boolean z3;
        this.f992a = oVar;
        setVisibility(oVar.isVisible() ? 0 : 8);
        setTitle(oVar.f2538e);
        setCheckable(oVar.isCheckable());
        if (oVar.f2545n.o()) {
            if ((oVar.f2545n.n() ? oVar.f2541j : oVar.f2539h) != 0) {
                z2 = true;
            } else {
                z2 = false;
            }
        } else {
            z2 = false;
        }
        oVar.f2545n.n();
        if (z2) {
            o oVar2 = this.f992a;
            if (oVar2.f2545n.o()) {
                if ((oVar2.f2545n.n() ? oVar2.f2541j : oVar2.f2539h) != 0) {
                    z3 = true;
                } else {
                    z3 = false;
                }
            } else {
                z3 = false;
            }
            i2 = z3 ? 0 : 8;
        }
        if (i2 == 0) {
            TextView textView = this.f;
            o oVar3 = this.f992a;
            char c2 = oVar3.f2545n.n() ? oVar3.f2541j : oVar3.f2539h;
            if (c2 == 0) {
                string = "";
            } else {
                m mVar = oVar3.f2545n;
                Resources resources = mVar.f2509a.getResources();
                StringBuilder sb = new StringBuilder();
                if (ViewConfiguration.get(mVar.f2509a).hasPermanentMenuKey()) {
                    sb.append(resources.getString(R.string.abc_prepend_shortcut_label));
                }
                int i3 = mVar.n() ? oVar3.f2542k : oVar3.f2540i;
                o.c(sb, i3, 65536, resources.getString(R.string.abc_menu_meta_shortcut_label));
                o.c(sb, i3, 4096, resources.getString(R.string.abc_menu_ctrl_shortcut_label));
                o.c(sb, i3, 2, resources.getString(R.string.abc_menu_alt_shortcut_label));
                o.c(sb, i3, 1, resources.getString(R.string.abc_menu_shift_shortcut_label));
                o.c(sb, i3, 4, resources.getString(R.string.abc_menu_sym_shortcut_label));
                o.c(sb, i3, 8, resources.getString(R.string.abc_menu_function_shortcut_label));
                if (c2 == '\b') {
                    sb.append(resources.getString(R.string.abc_menu_delete_shortcut_label));
                } else if (c2 == '\n') {
                    sb.append(resources.getString(R.string.abc_menu_enter_shortcut_label));
                } else if (c2 != ' ') {
                    sb.append(c2);
                } else {
                    sb.append(resources.getString(R.string.abc_menu_space_shortcut_label));
                }
                string = sb.toString();
            }
            textView.setText(string);
        }
        if (this.f.getVisibility() != i2) {
            this.f.setVisibility(i2);
        }
        setIcon(oVar.getIcon());
        setEnabled(oVar.isEnabled());
        setSubMenuArrowVisible(oVar.hasSubMenu());
        setContentDescription(oVar.f2548q);
    }

    @Override // p011i.z
    public o getItemData() {
        return this.f992a;
    }

    @Override // android.view.View
    public final void onFinishInflate() {
        super.onFinishInflate();
        setBackground(this.f998j);
        TextView textView = (TextView) findViewById(R.id.title);
        this.f994d = textView;
        int i2 = this.f999k;
        if (i2 != -1) {
            textView.setTextAppearance(this.f1000l, i2);
        }
        this.f = (TextView) findViewById(R.id.shortcut);
        ImageView imageView = (ImageView) findViewById(R.id.submenuarrow);
        this.g = imageView;
        if (imageView != null) {
            imageView.setImageDrawable(this.f1002n);
        }
        this.f996h = (ImageView) findViewById(R.id.group_divider);
        this.f997i = (LinearLayout) findViewById(R.id.content);
    }

    @Override // android.widget.LinearLayout, android.view.View
    public final void onMeasure(int i2, int i3) {
        if (this.b != null && this.f1001m) {
            ViewGroup.LayoutParams layoutParams = getLayoutParams();
            LinearLayout.LayoutParams layoutParams2 = (LinearLayout.LayoutParams) this.b.getLayoutParams();
            int i4 = layoutParams.height;
            if (i4 > 0 && layoutParams2.width <= 0) {
                layoutParams2.width = i4;
            }
        }
        super.onMeasure(i2, i3);
    }

    public void setCheckable(boolean z2) {
        CompoundButton compoundButton;
        View view;
        if (!z2 && this.f993c == null && this.f995e == null) {
            return;
        }
        if ((this.f992a.f2555x & 4) != 0) {
            if (this.f993c == null) {
                RadioButton radioButton = (RadioButton) getInflater().inflate(R.layout.abc_list_menu_item_radio, (ViewGroup) this, false);
                this.f993c = radioButton;
                LinearLayout linearLayout = this.f997i;
                if (linearLayout != null) {
                    linearLayout.addView(radioButton, -1);
                } else {
                    addView(radioButton, -1);
                }
            }
            compoundButton = this.f993c;
            view = this.f995e;
        } else {
            if (this.f995e == null) {
                CheckBox checkBox = (CheckBox) getInflater().inflate(R.layout.abc_list_menu_item_checkbox, (ViewGroup) this, false);
                this.f995e = checkBox;
                LinearLayout linearLayout2 = this.f997i;
                if (linearLayout2 != null) {
                    linearLayout2.addView(checkBox, -1);
                } else {
                    addView(checkBox, -1);
                }
            }
            compoundButton = this.f995e;
            view = this.f993c;
        }
        if (z2) {
            compoundButton.setChecked(this.f992a.isChecked());
            if (compoundButton.getVisibility() != 0) {
                compoundButton.setVisibility(0);
            }
            if (view == null || view.getVisibility() == 8) {
                return;
            }
            view.setVisibility(8);
            return;
        }
        CheckBox checkBox2 = this.f995e;
        if (checkBox2 != null) {
            checkBox2.setVisibility(8);
        }
        RadioButton radioButton2 = this.f993c;
        if (radioButton2 != null) {
            radioButton2.setVisibility(8);
        }
    }

    public void setChecked(boolean z2) {
        CompoundButton compoundButton;
        if ((this.f992a.f2555x & 4) != 0) {
            if (this.f993c == null) {
                RadioButton radioButton = (RadioButton) getInflater().inflate(R.layout.abc_list_menu_item_radio, (ViewGroup) this, false);
                this.f993c = radioButton;
                LinearLayout linearLayout = this.f997i;
                if (linearLayout != null) {
                    linearLayout.addView(radioButton, -1);
                } else {
                    addView(radioButton, -1);
                }
            }
            compoundButton = this.f993c;
        } else {
            if (this.f995e == null) {
                CheckBox checkBox = (CheckBox) getInflater().inflate(R.layout.abc_list_menu_item_checkbox, (ViewGroup) this, false);
                this.f995e = checkBox;
                LinearLayout linearLayout2 = this.f997i;
                if (linearLayout2 != null) {
                    linearLayout2.addView(checkBox, -1);
                } else {
                    addView(checkBox, -1);
                }
            }
            compoundButton = this.f995e;
        }
        compoundButton.setChecked(z2);
    }

    public void setForceShowIcon(boolean z2) {
        this.f1005q = z2;
        this.f1001m = z2;
    }

    public void setGroupDividerEnabled(boolean z2) {
        ImageView imageView = this.f996h;
        if (imageView != null) {
            imageView.setVisibility((this.f1003o || !z2) ? 8 : 0);
        }
    }

    public void setIcon(Drawable drawable) {
        this.f992a.f2545n.getClass();
        boolean z2 = this.f1005q;
        if (z2 || this.f1001m) {
            ImageView imageView = this.b;
            if (imageView == null && drawable == null && !this.f1001m) {
                return;
            }
            if (imageView == null) {
                ImageView imageView2 = (ImageView) getInflater().inflate(R.layout.abc_list_menu_item_icon, (ViewGroup) this, false);
                this.b = imageView2;
                LinearLayout linearLayout = this.f997i;
                if (linearLayout != null) {
                    linearLayout.addView(imageView2, 0);
                } else {
                    addView(imageView2, 0);
                }
            }
            if (drawable == null && !this.f1001m) {
                this.b.setVisibility(8);
                return;
            }
            ImageView imageView3 = this.b;
            if (!z2) {
                drawable = null;
            }
            imageView3.setImageDrawable(drawable);
            if (this.b.getVisibility() != 0) {
                this.b.setVisibility(0);
            }
        }
    }

    public void setTitle(CharSequence charSequence) {
        if (charSequence == null) {
            if (this.f994d.getVisibility() != 8) {
                this.f994d.setVisibility(8);
            }
        } else {
            this.f994d.setText(charSequence);
            if (this.f994d.getVisibility() != 0) {
                this.f994d.setVisibility(0);
            }
        }
    }
}
