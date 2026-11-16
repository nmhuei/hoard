package p006e;

import android.content.DialogInterface;
import android.graphics.drawable.Drawable;
import android.view.ContextThemeWrapper;
import android.view.LayoutInflater;
import android.view.View;
import p011i.n;

/* JADX INFO: renamed from: e.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0098b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ContextThemeWrapper f2121a;
    public final LayoutInflater b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Drawable f2122c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public CharSequence f2123d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public View f2124e;
    public n f;
    public Object g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public DialogInterface.OnClickListener f2125h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f2126i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f2127j = -1;

    public C0098b(ContextThemeWrapper contextThemeWrapper) {
        this.f2121a = contextThemeWrapper;
        this.b = (LayoutInflater) contextThemeWrapper.getSystemService("layout_inflater");
    }
}
