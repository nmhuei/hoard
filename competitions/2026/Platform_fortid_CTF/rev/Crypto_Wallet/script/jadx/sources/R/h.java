package R;

import android.widget.EditText;
import java.lang.ref.WeakReference;

/* JADX INFO: loaded from: classes.dex */
public final class h extends androidx.emoji2.text.g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final WeakReference f590a;

    public h(EditText editText) {
        this.f590a = new WeakReference(editText);
    }

    @Override // androidx.emoji2.text.g
    public final void a() {
        i.a((EditText) this.f590a.get(), 1);
    }
}
