package K;

import android.view.ContentInfo;
import android.view.View;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public abstract class H {
    public static String[] a(View view) {
        return view.getReceiveContentMimeTypes();
    }

    public static C0014f b(View view, C0014f c0014f) {
        ContentInfo contentInfoV = c0014f.f448a.v();
        Objects.requireNonNull(contentInfoV);
        ContentInfo contentInfoPerformReceiveContent = view.performReceiveContent(contentInfoV);
        if (contentInfoPerformReceiveContent == null) {
            return null;
        }
        return contentInfoPerformReceiveContent == contentInfoV ? c0014f : new C0014f(new C.g(contentInfoPerformReceiveContent));
    }
}
