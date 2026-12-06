package p006e;

import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.drawable.Drawable;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.ViewStub;
import android.view.Window;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.ListAdapter;
import android.widget.TextView;
import androidx.appcompat.app.AlertController$RecycleListView;
import androidx.core.widget.NestedScrollView;
import com.fortid.cryptowallet.R;
import com.google.android.material.datepicker.j;
import java.lang.ref.WeakReference;
import p004d.a;

/* JADX INFO: renamed from: e.e, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0101e {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f2129a;
    public final DialogInterfaceC0102f b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Window f2130c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public CharSequence f2131d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public AlertController$RecycleListView f2132e;
    public Button f;
    public Button g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Button f2133h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public NestedScrollView f2134i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Drawable f2135j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ImageView f2136k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public TextView f2137l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public TextView f2138m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public View f2139n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public ListAdapter f2140o;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final int f2142q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final int f2143r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final int f2144s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final int f2145t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final boolean f2146u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final HandlerC0099c f2147v;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f2141p = -1;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final j f2148w = new j(1, this);

    public C0101e(Context context, DialogInterfaceC0102f dialogInterfaceC0102f, Window window) {
        this.f2129a = context;
        this.b = dialogInterfaceC0102f;
        this.f2130c = window;
        HandlerC0099c handlerC0099c = new HandlerC0099c();
        handlerC0099c.f2128a = new WeakReference(dialogInterfaceC0102f);
        this.f2147v = handlerC0099c;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(null, a.f1980e, R.attr.alertDialogStyle, 0);
        this.f2142q = typedArrayObtainStyledAttributes.getResourceId(0, 0);
        typedArrayObtainStyledAttributes.getResourceId(2, 0);
        this.f2143r = typedArrayObtainStyledAttributes.getResourceId(4, 0);
        typedArrayObtainStyledAttributes.getResourceId(5, 0);
        this.f2144s = typedArrayObtainStyledAttributes.getResourceId(7, 0);
        this.f2145t = typedArrayObtainStyledAttributes.getResourceId(3, 0);
        this.f2146u = typedArrayObtainStyledAttributes.getBoolean(6, true);
        typedArrayObtainStyledAttributes.getDimensionPixelSize(1, 0);
        typedArrayObtainStyledAttributes.recycle();
        dialogInterfaceC0102f.f().f(1);
    }

    public static ViewGroup a(View view, View view2) {
        if (view == null) {
            if (view2 instanceof ViewStub) {
                view2 = ((ViewStub) view2).inflate();
            }
            return (ViewGroup) view2;
        }
        if (view2 != null) {
            ViewParent parent = view2.getParent();
            if (parent instanceof ViewGroup) {
                ((ViewGroup) parent).removeView(view2);
            }
        }
        if (view instanceof ViewStub) {
            view = ((ViewStub) view).inflate();
        }
        return (ViewGroup) view;
    }
}
