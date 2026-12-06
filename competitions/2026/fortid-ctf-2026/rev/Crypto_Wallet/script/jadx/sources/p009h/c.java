package p009h;

import android.content.Context;
import android.content.ContextWrapper;
import android.content.res.AssetManager;
import android.content.res.Configuration;
import android.content.res.Resources;
import android.view.LayoutInflater;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class c extends ContextWrapper {
    public static Configuration f;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2379a;
    public Resources.Theme b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public LayoutInflater f2380c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Configuration f2381d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Resources f2382e;

    public c(Context context, int i2) {
        super(context);
        this.f2379a = i2;
    }

    public final void a(Configuration configuration) {
        if (this.f2382e != null) {
            throw new IllegalStateException("getResources() or getAssets() has already been called");
        }
        if (this.f2381d != null) {
            throw new IllegalStateException("Override configuration has already been set");
        }
        this.f2381d = new Configuration(configuration);
    }

    @Override // android.content.ContextWrapper
    public final void attachBaseContext(Context context) {
        super.attachBaseContext(context);
    }

    public final void b() {
        if (this.b == null) {
            this.b = getResources().newTheme();
            Resources.Theme theme = getBaseContext().getTheme();
            if (theme != null) {
                this.b.setTo(theme);
            }
        }
        this.b.applyStyle(this.f2379a, true);
    }

    @Override // android.content.ContextWrapper, android.content.Context
    public final AssetManager getAssets() {
        return getResources().getAssets();
    }

    /* JADX WARN: Code duplicated, block: B:13:0x002c  */
    @Override // android.content.ContextWrapper, android.content.Context
    public final Resources getResources() {
        if (this.f2382e == null) {
            Configuration configuration = this.f2381d;
            if (configuration == null) {
                this.f2382e = super.getResources();
            } else {
                if (f == null) {
                    Configuration configuration2 = new Configuration();
                    configuration2.fontScale = 0.0f;
                    f = configuration2;
                }
                if (configuration.equals(f)) {
                    this.f2382e = super.getResources();
                } else {
                    this.f2382e = createConfigurationContext(this.f2381d).getResources();
                }
            }
        }
        return this.f2382e;
    }

    @Override // android.content.ContextWrapper, android.content.Context
    public final Object getSystemService(String str) {
        if (!"layout_inflater".equals(str)) {
            return getBaseContext().getSystemService(str);
        }
        if (this.f2380c == null) {
            this.f2380c = LayoutInflater.from(getBaseContext()).cloneInContext(this);
        }
        return this.f2380c;
    }

    @Override // android.content.ContextWrapper, android.content.Context
    public final Resources.Theme getTheme() {
        Resources.Theme theme = this.b;
        if (theme != null) {
            return theme;
        }
        if (this.f2379a == 0) {
            this.f2379a = R.style.Theme_AppCompat_Light;
        }
        b();
        return this.b;
    }

    @Override // android.content.ContextWrapper, android.content.Context
    public final void setTheme(int i2) {
        if (this.f2379a != i2) {
            this.f2379a = i2;
            b();
        }
    }
}
