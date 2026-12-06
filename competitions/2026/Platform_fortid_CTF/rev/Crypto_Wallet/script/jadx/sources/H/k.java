package H;

import android.R;
import android.content.Context;
import android.graphics.drawable.Drawable;
import android.view.ContextThemeWrapper;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.TextView;
import androidx.appcompat.app.AlertController$RecycleListView;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import java.util.ArrayList;
import java.util.Collections;
import p006e.C0097a;
import p006e.C0098b;
import p006e.C0100d;
import p006e.C0101e;
import p006e.DialogInterfaceC0102f;

/* JADX INFO: loaded from: classes.dex */
public final class k implements L.p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f206a;
    public final Object b;

    public k(Context context) {
        int i2 = DialogInterfaceC0102f.i(context, 0);
        this.b = new C0098b(new ContextThemeWrapper(context, DialogInterfaceC0102f.i(context, i2)));
        this.f206a = i2;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r7v1, types: [android.widget.ListAdapter] */
    /* JADX WARN: Type inference failed for: r7v3 */
    /* JADX WARN: Type inference failed for: r7v4 */
    public DialogInterfaceC0102f a() {
        C0098b c0098b = (C0098b) this.b;
        DialogInterfaceC0102f dialogInterfaceC0102f = new DialogInterfaceC0102f(c0098b.f2121a, this.f206a);
        View view = c0098b.f2124e;
        C0101e c0101e = dialogInterfaceC0102f.f;
        if (view != null) {
            c0101e.f2139n = view;
        } else {
            CharSequence charSequence = c0098b.f2123d;
            if (charSequence != null) {
                c0101e.f2131d = charSequence;
                TextView textView = c0101e.f2137l;
                if (textView != null) {
                    textView.setText(charSequence);
                }
            }
            Drawable drawable = c0098b.f2122c;
            if (drawable != null) {
                c0101e.f2135j = drawable;
                ImageView imageView = c0101e.f2136k;
                if (imageView != null) {
                    imageView.setVisibility(0);
                    c0101e.f2136k.setImageDrawable(drawable);
                }
            }
        }
        if (c0098b.g != null) {
            AlertController$RecycleListView alertController$RecycleListView = (AlertController$RecycleListView) c0098b.b.inflate(c0101e.f2143r, (ViewGroup) null);
            int i2 = c0098b.f2126i ? c0101e.f2144s : c0101e.f2145t;
            Object obj = c0098b.g;
            ?? c0100d = obj;
            if (obj == null) {
                c0100d = new C0100d(c0098b.f2121a, i2, R.id.text1, null);
            }
            c0101e.f2140o = c0100d;
            c0101e.f2141p = c0098b.f2127j;
            if (c0098b.f2125h != null) {
                alertController$RecycleListView.setOnItemClickListener(new C0097a(c0098b, c0101e));
            }
            if (c0098b.f2126i) {
                alertController$RecycleListView.setChoiceMode(1);
            }
            c0101e.f2132e = alertController$RecycleListView;
        }
        dialogInterfaceC0102f.setCancelable(true);
        dialogInterfaceC0102f.setCanceledOnTouchOutside(true);
        dialogInterfaceC0102f.setOnCancelListener(null);
        dialogInterfaceC0102f.setOnDismissListener(null);
        p011i.n nVar = c0098b.f;
        if (nVar != null) {
            dialogInterfaceC0102f.setOnKeyListener(nVar);
        }
        return dialogInterfaceC0102f;
    }

    @Override // L.p
    public boolean k(View view) {
        ((BottomSheetBehavior) this.b).B(this.f206a);
        return true;
    }

    public k() {
        this.f206a = 1;
        this.b = Collections.singletonList(null);
    }

    public k(ArrayList arrayList) {
        this.f206a = 0;
        this.b = arrayList;
    }

    public k(BottomSheetBehavior bottomSheetBehavior, int i2) {
        this.b = bottomSheetBehavior;
        this.f206a = i2;
    }
}
