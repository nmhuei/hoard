package B;

import android.content.res.ColorStateList;
import android.content.res.Configuration;
import android.content.res.Resources;

/* JADX INFO: loaded from: classes.dex */
public final class j {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ColorStateList f25a;
    public final Configuration b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f26c;

    public j(ColorStateList colorStateList, Configuration configuration, Resources.Theme theme) {
        this.f25a = colorStateList;
        this.b = configuration;
        this.f26c = theme == null ? 0 : theme.hashCode();
    }
}
