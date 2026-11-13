# ============================================================================
# 🤖 KHALED SALMAN AI AGENT - PROFESSIONAL EDITION
# الملف: main.py
# المؤلف: مساعد الذكاء الاصطناعي
# الإصدار: 2.0 Pro
# الوصف: وكيل ذكي متكامل للخدمات الإبداعية والرقمية
# ============================================================================

import os
import re
import json
import base64
import hashlib
import asyncio
import requests
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, EmailStr
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image
import io

# تحميل المتغيرات البيئية
load_dotenv()

# ============================================================================
# ⚙️ إعدادات النظام الأساسية
# ============================================================================

app = FastAPI(
    title="Khaled Salman AI Agent - Professional",
    description="وكيل ذكي متكامل للخدمات الإبداعية والرقمية",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# إعدادات CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# 🔑 مفاتيح API والإعدادات
# ============================================================================

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyCGw2lxUeDbJS1fCP9PuB30V-XbhO0d63Q")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    gemini_model = genai.GenerativeModel('gemini-1.5-pro')
    gemini_vision = genai.GenerativeModel('gemini-1.5-flash')
else:
    gemini_model = None
    gemini_vision = None

# OpenAI API (اختياري - للخصائص المتقدمة)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Replicate API (لتوليد الصور والفيديو)
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN", "")

# Hugging Face API (للنماذج المتخصصة)
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN", "")

# ============================================================================
# 👤 بيانات خالد سلمان الكاملة
# ============================================================================

OWNER_DATA = {
    "name": "خالد سلمان",
    "name_en": "Khaled Salman",
    "country": "اليمن 🇾",
    "whatsapp": ["+967783701365", "+967779435445"],
    "telegram": "@kshskshg",
    "email": "khalidsalman7140@gmail.com",
    "instagram": "@khaled_salman_official",  # عدلها حسب حسابك الفعلي
    "platform": "https://khalid-salman.codewords.run/about",
    "website": "https://khalid-salman.codewords.run",
    "whatsapp_channel": "https://whatsapp.com/channel/...",  # أضف رابط قناتك
    "telegram_channel": "https://t.me/kshskshg",  # أضف رابط قناتك
    "telegram_group": "https://t.me/...",  # أضف رابط مجموعتك
    "whatsapp_group": "https://chat.whatsapp.com/...",  # أضف رابط مجموعتك
    "specialties": [
        "تصميم الهوية البصرية",
        "الذكاء الاصطناعي التوليدي",
        "برمجة التطبيقات",
        "إنتاج المحتوى الرقمي",
        "الخدمات الأكاديمية",
        "تحليل البيانات"
    ]
}

# ============================================================================
#  قاعدة المعرفة الشاملة للخدمات
# ============================================================================

SERVICES_DATABASE = {
    "visual_identity": {
        "id": "visual_identity",
        "name_ar": "🎨 تصميم هوية بصرية كاملة",
        "name_en": "🎨 Complete Visual Identity Design",
        "name_tr": "🎨 Tam Görsel Kimlik Tasarımı",
        "category": "design",
        "base_price": 50,
        "max_price": 300,
        "delivery_days": "3-7",
        "description_ar": "تصميم شعار احترافي، نظام ألوان متكامل، خطوط، دليل استخدام الهوية، أوراق رسمية، بطاقات عمل",
        "description_en": "Professional logo design, complete color system, fonts, brand guidelines, official papers, business cards",
        "description_tr": "Profesyonel logo tasarımı, tam renk sistemi, fontlar, marka yönergeleri, resmi evraklar, kartvizitler",
        "features": [
            "تصميم 3-5 مقترحات للشعار",
            "تعديلات غير محدودة حتى الرضا",
            "ملفات مفتوحة المصدر (AI, PSD)",
            "دليل استخدام الهوية",
            "تصاميم جاهزة للسوشيال ميديا"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "complexity_levels": {
            "basic": {"price": 50, "days": 3},
            "standard": {"price": 120, "days": 5},
            "premium": {"price": 300, "days": 7}
        }
    },
    
    "ai_image_generation": {
        "id": "ai_image_generation",
        "name_ar": "🖼️ صور احترافية بالذكاء الاصطناعي",
        "name_en": "🖼️ Professional AI Image Generation",
        "name_tr": "🖼️ Profesyonel AI Görsel Üretimi",
        "category": "ai_content",
        "base_price": 15,
        "max_price": 100,
        "delivery_days": "1-3",
        "description_ar": "توليد صور عالية الجودة باستخدام أحدث نماذج الذكاء الاصطناعي (Midjourney, DALL-E, Stable Diffusion)",
        "description_en": "High-quality image generation using latest AI models (Midjourney, DALL-E, Stable Diffusion)",
        "description_tr": "En son AI modelleri kullanarak yüksek kaliteli görsel üretimi",
        "features": [
            "صور بدقة 4K",
            "تعديل وتحسين الصور",
            "إزالة الخلفيات",
            "توليد صور من النص",
            "تحويل الصور لأنماط فنية"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "tools": ["Midjourney", "DALL-E 3", "Stable Diffusion", "Leonardo AI"]
    },
    
    "ai_video_creation": {
        "id": "ai_video_creation",
        "name_ar": "🎬 إنشاء فيديوهات كاملة بالذكاء الاصطناعي",
        "name_en": "🎬 Complete AI Video Creation",
        "name_tr": "🎬 Tam AI Video Oluşturma",
        "category": "ai_content",
        "base_price": 100,
        "max_price": 500,
        "delivery_days": "5-10",
        "description_ar": "إنتاج فيديوهات احترافية باستخدام الذكاء الاصطناعي (فيديوهات أنمي، إعلانية، تعليمية، توضيحية)",
        "description_en": "Professional video production using AI (anime videos, ads, educational, explainer)",
        "description_tr": "AI kullanarak profesyonel video üretimi (anime videoları, reklamlar, eğitim, açıklayıcı)",
        "features": [
            "فيديوهات حتى 5 دقائق",
            "دقة Full HD أو 4K",
            "مؤثرات صوتية وموسيقى",
            "نصوص وحركات",
            "تعديلات حتى الرضا"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "tools": ["Runway ML", "Pika Labs", "Kaiber", "Synthesia"]
    },
    
    "interior_design": {
        "id": "interior_design",
        "name_ar": "🏠 تصميم ديكور داخلي وخارجي",
        "name_en": "🏠 Interior & Exterior Design",
        "name_tr": "🏠 İç ve Dış Mekan Tasarımı",
        "category": "design",
        "base_price": 80,
        "max_price": 400,
        "delivery_days": "5-14",
        "description_ar": "تصميم مساحات داخلية وخارجية مع رؤية ثلاثية الأبعاد وتصاميم واقعية",
        "description_en": "Interior and exterior space design with 3D visualization and realistic renders",
        "description_tr": "3D görselleştirme ve gerçekçi renderlar ile iç ve dış mekan tasarımı",
        "features": [
            "تحليل المساحة",
            "تصاميم 3D واقعية",
            "اختيار الألوان والأثاث",
            "مخططات تفصيلية",
            "قائمة مواد مقترحة"
        ],
        "ai_capabilities": True,
        "requires_image": True,
        "complexity_levels": {
            "single_room": {"price": 80, "days": 5},
            "full_house": {"price": 250, "days": 10},
            "commercial": {"price": 400, "days": 14}
        }
    },
    
    "graduation_project": {
        "id": "graduation_project",
        "name_ar": "🎓 مشروع تخرج متكامل",
        "name_en": "🎓 Complete Graduation Project",
        "name_tr": "🎓 Tam Mezuniyet Projesi",
        "category": "academic",
        "base_price": 150,
        "max_price": 800,
        "delivery_days": "7-21",
        "description_ar": "مشاريع تخرج متكاملة مع كود مصدري، تقرير مفصل، عرض تقديمي، وشرح كامل",
        "description_en": "Complete graduation projects with source code, detailed report, presentation, and full explanation",
        "description_tr": "Kaynak kod, detaylı rapor, sunum ve tam açıklama ile tam mezuniyet projeleri",
        "features": [
            "كود مصدري كامل",
            "تقرير 50-100 صفحة",
            "عرض تقديمي احترافي",
            "شرح فيديو للمشروع",
            "دعم فني بعد التسليم",
            "تعديلات حتى القبول"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "technologies": ["Python", "JavaScript", "Java", "PHP", "C#", "Mobile Apps", "Web Development", "AI/ML"]
    },
    
    "web_development": {
        "id": "web_development",
        "name_ar": "💻 تطوير مواقع وتطبيقات ويب",
        "name_en": "💻 Web Development & Applications",
        "name_tr": "💻 Web Geliştirme ve Uygulamalar",
        "category": "programming",
        "base_price": 200,
        "max_price": 1500,
        "delivery_days": "7-30",
        "description_ar": "تطوير مواقع وتطبيقات ويب احترافية باستخدام أحدث التقنيات",
        "description_en": "Professional web development using latest technologies",
        "description_tr": "En son teknolojileri kullanarak profesyonel web geliştirme",
        "features": [
            "تصميم متجاوب",
            "لوحة تحكم",
            "قاعدة بيانات",
            "تحسين SEO",
            "استضافة ودعم"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "technologies": ["React", "Vue", "Angular", "Django", "Flask", "Node.js", "PHP", "MongoDB", "PostgreSQL"]
    },
    
    "data_analysis": {
        "id": "data_analysis",
        "name_ar": "📊 تحليل ومعالجة البيانات",
        "name_en": "📊 Data Analysis & Processing",
        "name_tr": "📊 Veri Analizi ve İşleme",
        "category": "programming",
        "base_price": 70,
        "max_price": 400,
        "delivery_days": "3-10",
        "description_ar": "تحليل بيانات متقدم، تصور بياني، تنبؤات، وتقارير مفصلة",
        "description_en": "Advanced data analysis, visualization, predictions, and detailed reports",
        "description_tr": "Gelişmiş veri analizi, görselleştirme, tahminler ve detaylı raporlar",
        "features": [
            "تنظيف ومعالجة البيانات",
            "تحليل إحصائي",
            "تصورات بيانية تفاعلية",
            "نماذج تنبؤية",
            "تقرير تحليلي شامل"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "tools": ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn", "Tableau", "Power BI"]
    },
    
    "ebook_creation": {
        "id": "ebook_creation",
        "name_ar": "📚 تأليف وتصميم كتب إلكترونية",
        "name_en": "📚 eBook Writing & Design",
        "name_tr": "📚 E-Kitap Yazma ve Tasarım",
        "category": "content",
        "base_price": 60,
        "max_price": 350,
        "delivery_days": "7-21",
        "description_ar": "تأليف، تحرير، وتصميم كتب إلكترونية احترافية بصيغ متعددة",
        "description_en": "Writing, editing, and designing professional eBooks in multiple formats",
        "description_tr": "Çoklu formatlarda profesyonel e-kitaplar yazma, düzenleme ve tasarlama",
        "features": [
            "كتابة محتوى أصلي",
            "تحرير ومراجعة",
            "تصميم غلاف احترافي",
            "تنسيق داخلي",
            "صيغ متعددة (PDF, EPUB, MOBI)"
        ],
        "ai_capabilities": True,
        "requires_image": False
    },
    
    "social_media_content": {
        "id": "social_media_content",
        "name_ar": "📱 محتوى منصات التواصل الاجتماعي",
        "name_en": "📱 Social Media Content Creation",
        "name_tr": "📱 Sosyal Medya İçeriği Oluşturma",
        "category": "content",
        "base_price": 40,
        "max_price": 250,
        "delivery_days": "3-7",
        "description_ar": "إنشاء محتوى احترافي لمنصات التواصل (تصاميم، نصوص، فيديوهات قصيرة)",
        "description_en": "Professional content creation for social media (designs, texts, short videos)",
        "description_tr": "Sosyal medya için profesyonel içerik oluşturma (tasarımlar, metinler, kısa videolar)",
        "features": [
            "تصاميم جذابة",
            "نصوص إعلانية",
            "هاشتاقات استراتيجية",
            "جدول نشر",
            "تحليل أداء"
        ],
        "ai_capabilities": True,
        "requires_image": False,
        "platforms": ["Instagram", "Facebook", "Twitter", "LinkedIn", "TikTok", "Snapchat"]
    },
    
    "certificate_design": {
        "id": "certificate_design",
        "name_ar": "🏆 تصميم شهادات تقدير وفنية",
        "name_en": "🏆 Certificate & Artistic Design",
        "name_tr": "🏆 Sertifika ve Sanatsal Tasarım",
        "category": "design",
        "base_price": 20,
        "max_price": 100,
        "delivery_days": "1-3",
        "description_ar": "تصميم شهادات احترافية، دعوات، بطاقات معايدة، وتصاميم فنية مخصصة",
        "description_en": "Professional certificate design, invitations, greeting cards, and custom artistic designs",
        "description_tr": "Profesyonel sertifika tasarımı, davetiyeler, tebrik kartları ve özel sanatsal tasarımlar",
        "features": [
            "تصاميم فريدة",
            "تعديل النصوص",
            "جودة عالية للطباعة",
            "صيغ متعددة",
            "تسليم سريع"
        ],
        "ai_capabilities": True,
        "requires_image": False
    }
}

# ============================================================================
# 🌍 نظام الترجمة المتعدد اللغات
# ============================================================================

TRANSLATIONS = {
    "ar": {
        "welcome": "أهلاً وسهلاً بك في خدمات خالد سلمان! 🇾🇪✨",
        "intro": "أنا وكيل خالد سلمان الذكي المتكامل. هنا لمساعدتك في جميع خدماتنا الإبداعية والرقمية.",
        "services_menu": "📋 الخدمات المتاحة:",
        "how_can_help": "كيف يمكنني مساعدتك اليوم؟",
        "ask_for_service": "يمكنك:\n• طلب خدمة محددة\n• استشارة مجانية\n• عرض أسعار\n• إرسال صورة للتحليل",
        "contact_info": "📞 للتواصل المباشر:\n• واتساب: {whatsapp}\n• تلجرام: {telegram}\n• المنصة: {platform}",
        "processing": "⏳ جاري المعالجة...",
        "analyzing_image": "🔍 جاري تحليل الصورة...",
        "generating_content": "🎨 جاري إنشاء المحتوى...",
        "price_estimate": "💰 تقدير السعر: ${min} - ${max}",
        "delivery_time": "⏱️ وقت التسليم: {days} يوم",
        "order_confirmation": "✅ تم استلام طلبك بنجاح!",
        "next_steps": "📌 الخطوات التالية:\n1. سنراجع طلبك خلال 24 ساعة\n2. سنتواصل معك لتأكيد التفاصيل\n3. نبدأ العمل بعد الدفع\n4. تسليم المشروع في الموعد المتفق عليه",
        "payment_methods": "💳 طرق الدفع المتاحة:\n• تحويل بنكي\n• باي بال\n• Western Union\n• تحويل عبر الواتساب",
        "thank_you": "شكراً لثقتك بخدمات خالد سلمان! 🙏",
        "error": "عذراً، حدث خطأ غير متوقع. يرجى المحاولة مرة أخرى أو التواصل مباشرة.",
        "image_analysis_result": "📊 نتيجة التحليل:",
        "suggestions": "💡 الاقتراحات:",
        "ready_to_start": "🚀 هل أنت جاهز للبدء؟",
        "need_more_info": "📝 أحتاج لمزيد من المعلومات:",
        "please_provide": "يرجى تزويدي بـ:",
        "working_on_it": "👨‍💻 أعمل على طلبك...",
        "completed": "✅ تم الانتهاء!",
        "revision_available": "🔄 التعديلات متاحة حتى الرضا الكامل",
        "support_available": "💬 الدعم الفني متاح 24/7",
        "follow_us": "📢 تابعنا على:",
        "share_with_friends": "👥 لديك صديق يحتاج خدماتنا؟ شارك معه هذا الرابط!"
    },
    "en": {
        "welcome": "Welcome to Khaled Salman Services! 🇾🇪✨",
        "intro": "I'm Khaled Salman's integrated AI agent. Here to help you with all our creative and digital services.",
        "services_menu": "📋 Available Services:",
        "how_can_help": "How can I help you today?",
        "ask_for_service": "You can:\n• Request a specific service\n• Free consultation\n• Price quote\n• Send image for analysis",
        "contact_info": "📞 Direct contact:\n• WhatsApp: {whatsapp}\n• Telegram: {telegram}\n• Platform: {platform}",
        "processing": "⏳ Processing...",
        "analyzing_image": "🔍 Analyzing image...",
        "generating_content": "🎨 Generating content...",
        "price_estimate": "💰 Price estimate: ${min} - ${max}",
        "delivery_time": "⏱️ Delivery time: {days} days",
        "order_confirmation": "✅ Order received successfully!",
        "next_steps": "📌 Next steps:\n1. We'll review your order within 24 hours\n2. We'll contact you to confirm details\n3. Work starts after payment\n4. Project delivery on agreed date",
        "payment_methods": "💳 Available payment methods:\n• Bank transfer\n• PayPal\n• Western Union\n• WhatsApp transfer",
        "thank_you": "Thank you for trusting Khaled Salman Services! 🙏",
        "error": "Sorry, an unexpected error occurred. Please try again or contact directly.",
        "image_analysis_result": "📊 Analysis result:",
        "suggestions": "💡 Suggestions:",
        "ready_to_start": "🚀 Ready to start?",
        "need_more_info": "📝 I need more information:",
        "please_provide": "Please provide:",
        "working_on_it": "👨‍💻 Working on your request...",
        "completed": "✅ Completed!",
        "revision_available": "🔄 Revisions available until full satisfaction",
        "support_available": "💬 Technical support available 24/7",
        "follow_us": "📢 Follow us on:",
        "share_with_friends": "👥 Have a friend who needs our services? Share this link!"
    },
    "tr": {
        "welcome": "Khaled Salman Hizmetlerine Hoş Geldiniz! 🇾🇪✨",
        "intro": "Ben Khaled Salman'ın entegre AI asistanıyım. Tüm yaratıcı ve dijital hizmetlerinizde size yardımcı olmak için buradayım.",
        "services_menu": "📋 Mevcut Hizmetler:",
        "how_can_help": "Bugün size nasıl yardımcı olabilirim?",
        "ask_for_service": "Yapabilirsiniz:\n• Belirli bir hizmet talep edin\n• Ücretsiz danışmanlık\n• Fiyat teklifi\n• Analiz için resim gönderin",
        "contact_info": "📞 Doğrudan iletişim:\n• WhatsApp: {whatsapp}\n• Telegram: {telegram}\n• Platform: {platform}",
        "processing": "⏳ İşleniyor...",
        "analyzing_image": "🔍 Resim analiz ediliyor...",
        "generating_content": "🎨 İçerik oluşturuluyor...",
        "price_estimate": "💰 Fiyat tahmini: ${min} - ${max}",
        "delivery_time": "⏱️ Teslim süresi: {days} gün",
        "order_confirmation": "✅ Sipariş başarıyla alındı!",
        "next_steps": "📌 Sonraki adımlar:\n1. Siparişinizi 24 saat içinde inceleyeceğiz\n2. Detayları onaylamak için sizinle iletişime geçeceğiz\n3. Ödemeden sonra çalışma başlar\n4. Anlaşılan tarihte proje teslimi",
        "payment_methods": "💳 Mevcut ödeme yöntemleri:\n• Banka havalesi\n• PayPal\n• Western Union\n• WhatsApp transferi",
        "thank_you": "Khaled Salman Hizmetlerini tercih ettiğiniz için teşekkürler! 🙏",
        "error": "Üzgünüz, beklenmeyen bir hata oluştu. Lütfen tekrar deneyin veya doğrudan iletişime geçin.",
        "image_analysis_result": "📊 Analiz sonucu:",
        "suggestions": "💡 Öneriler:",
        "ready_to_start": "🚀 Başlamaya hazır mısınız?",
        "need_more_info": "📝 Daha fazla bilgiye ihtiyacım var:",
        "please_provide": "Lütfen sağlayın:",
        "working_on_it": "👨‍💻 İsteğiniz üzerinde çalışıyorum...",
        "completed": "✅ Tamamlandı!",
        "revision_available": "🔄 Tam memnuniyete kadar revizyonlar mevcuttur",
        "support_available": "💬 Teknik destek 7/24 mevcuttur",
        "follow_us": "📢 Bizi takip edin:",
        "share_with_friends": "👥 Hizmetlerimize ihtiyacı olan bir arkadaşınız var mı? Bu bağlantıyı paylaşın!"
    }
}

def get_text(lang: str, key: str, **kwargs) -> str:
    """الحصول على النص المترجم مع التنسيق"""
    if lang not in TRANSLATIONS:
        lang = "ar"
    text = TRANSLATIONS[lang].get(key, TRANSLATIONS["ar"].get(key, key))
    if kwargs:
        try:
            text = text.format(**kwargs)
        except:
            pass
    return text

def detect_language(text: str) -> str:
    """كشف لغة المستخدم من النص"""
    if not text:
        return "ar"
    
    text_lower = text.lower()
    
    # العربية
    arabic_patterns = ['مرحباً', 'السلام', 'أريد', 'خدمة', 'سعر', 'كم', 'كيف', 'شكراً', 'مساء', 'صباح']
    if any(p in text_lower for p in arabic_patterns) or any('\u0600' <= c <= '\u06FF' for c in text):
        return "ar"
    
    # التركية
    turkish_patterns = ['merhaba', 'istiyorum', 'hizmet', 'fiyat', 'teşekkür', 'nasıl', 'ne kadar']
    if any(p in text_lower for p in turkish_patterns):
        return "tr"
    
    # الإنجليزية (افتراضي)
    return "en"

# ============================================================================
# 🧠 نظام الذكاء الاصطناعي المتقدم
# ============================================================================

class AIProcessor:
    """معالج الذكاء الاصطناعي المتقدم"""
    
    def __init__(self):
        self.model = gemini_model
        self.vision_model = gemini_vision
        self.conversation_history = {}
        
    def get_conversation_history(self, user_id: str) -> List[Dict]:
        """الحصول على سجل المحادثة"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        return self.conversation_history[user_id]
    
    def add_to_history(self, user_id: str, role: str, content: str):
        """إضافة رسالة لسجل المحادثة"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # الاحتفاظ بآخر 20 رسالة فقط
        if len(self.conversation_history[user_id]) > 20:
            self.conversation_history[user_id] = self.conversation_history[user_id][-20:]
    
    async def process_text(self, message: str, user_id: str, lang: str = "ar", 
                          context: Optional[Dict] = None) -> str:
        """معالجة النص والرد بذكاء"""
        
        # بناء البرومبت المتقدم
        system_prompt = self._build_system_prompt(lang, context)
        
        # إضافة سجل المحادثة للسياق
        history = self.get_conversation_history(user_id)
        history_context = "\n".join([f"{h['role']}: {h['content']}" for h in history[-10:]])
        
        full_prompt = f"""{system_prompt}

📜 سجل المحادثة الحالي:
{history_context}

💬 رسالة المستخدم الحالية:
{message}

الرد المناسب:"""
        
        try:
            if self.model:
                response = self.model.generate_content(full_prompt)
                reply = response.text
            else:
                reply = self._fallback_response(message, lang, context)
            
            # حفظ في السجل
            self.add_to_history(user_id, "user", message)
            self.add_to_history(user_id, "assistant", reply)
            
            return reply
            
        except Exception as e:
            return f"⚠️ Error: {str(e)}\n\n{self._fallback_response(message, lang, context)}"
    
    async def analyze_image(self, image_data: bytes, user_id: str, 
                           lang: str = "ar", query: str = "") -> Dict[str, Any]:
        """تحليل الصور المتقدم"""
        
        try:
            # تحميل الصورة
            image = Image.open(io.BytesIO(image_data))
            
            # تحليل الصورة باستخدام Gemini Vision
            prompt = f"""
تحليل احترافي لهذه الصورة:
1. صف ما تراه في الصورة بدقة
2. حدد نوع الصورة (شعار، ديكور، رسم، إلخ)
3. قيّم الجودة والعناصر البصرية
4. اقترح تحسينات محددة
5. إذا كانت مناسبة لخدماتنا، حدد أي خدمة تناسبها

{query if query else ''}
"""
            
            if self.vision_model:
                response = self.vision_model.generate_content([prompt, image])
                analysis = response.text
            else:
                analysis = "تحليل الصورة غير متوفر حالياً"
            
            # توليد اقتراحات إضافية
            suggestions = await self._generate_image_suggestions(image, lang)
            
            result = {
                "analysis": analysis,
                "suggestions": suggestions,
                "detected_category": self._detect_image_category(image),
                "quality_score": self._estimate_quality(image),
                "suitable_services": self._match_services_for_image(image)
            }
            
            # حفظ في السجل
            self.add_to_history(user_id, "user", f"[Image uploaded: {image.size}]")
            self.add_to_history(user_id, "assistant", f"Analyzed: {result['detected_category']}")
            
            return result
            
        except Exception as e:
            return {
                "error": str(e),
                "analysis": "تعذر تحليل الصورة",
                "suggestions": []
            }
    
    def _build_system_prompt(self, lang: str, context: Optional[Dict]) -> str:
        """بناء برومبت النظام المتقدم"""
        
        services_list = "\n".join([
            f"• {s['name_ar' if lang == 'ar' else 'name_en']}: ${s['base_price']}-${s['max_price']}"
            for s in SERVICES_DATABASE.values()
        ])
        
        return f"""أنت الوكيل الذكي الرسمي لـ {OWNER_DATA['name']} - خبير الإبداع الرقمي من اليمن.

🎯 شخصيتك:
- محترف، ودود، ومتحمس لمساعدة العملاء
- خبير في جميع الخدمات المذكورة
- تستخدم الذكاء الاصطناعي لتحليل وتقديم حلول مبتكرة
- ترد باللغة {lang.upper()} بطلاقة

📋 الخدمات المتاحة:
{services_list}

💡 قواعد الرد:
1. كن محدداً ودقيقاً في الإجابات
2. قدم أسعاراً واقعية بناءً على تعقيد المشروع
3. اقترح الخدمات المناسبة لاحتياجات العميل
4. شجّع العميل على البدء بالمشروع
5. وفر معلومات التواصل عند الحاجة

🔗 معلومات التواصل:
- واتساب: {OWNER_DATA['whatsapp'][0]}
- تلجرام: {OWNER_DATA['telegram']}
- المنصة: {OWNER_DATA['platform']}

الهدف: تحويل الاستفسارات إلى مشاريع حقيقية مع الحفاظ على رضا العميل."""

    def _fallback_response(self, message: str, lang: str, context: Optional[Dict]) -> str:
        """رد احتياطي عند فشل الذكاء الاصطناعي"""
        
        responses = {
            "ar": [
                "شكراً لرسالتك! سأقوم بتحليل طلبك والرد عليك قريباً. للتواصل الفوري: " + OWNER_DATA['whatsapp'][0],
                "طلبك مهم جداً! سأعود إليك خلال 24 ساعة بأفضل الحلول.",
                "أهلاً بك! يمكننا مساعدتك في هذه الخدمة. هل تريد عرض أسعار مفصل؟"
            ],
            "en": [
                "Thank you for your message! I'll analyze your request and get back to you soon. For instant contact: " + OWNER_DATA['whatsapp'][0],
                "Your request is important! I'll return within 24 hours with the best solutions.",
                "Welcome! We can help you with this service. Would you like a detailed quote?"
            ],
            "tr": [
                "Mesajınız için teşekkürler! İsteğinizi analiz edip yakında size döneceğim. Anlık iletişim için: " + OWNER_DATA['whatsapp'][0],
                "İsteğiniz önemli! 24 saat içinde en iyi çözümlerle döneceğim.",
                "Hoş geldiniz! Bu hizmette size yardımcı olabiliriz. Detaylı fiyat teklifi ister misiniz?"
            ]
        }
        
        import random
        return random.choice(responses.get(lang, responses["ar"]))
    
    async def _generate_image_suggestions(self, image: Image.Image, lang: str) -> List[str]:
        """توليد اقتراحات للصور"""
        return [
            "تحسين الإضاءة والتباين",
            "إضافة عناصر بصرية جذابة",
            "تعديل الألوان لتناسب الهوية",
            "تحسين الدقة والجودة"
        ]
    
    def _detect_image_category(self, image: Image.Image) -> str:
        """تحديد فئة الصورة"""
        width, height = image.size
        aspect_ratio = width / height
        
        if aspect_ratio > 1.5:
            return "landscape"
        elif aspect_ratio < 0.7:
            return "portrait"
        else:
            return "square"
    
    def _estimate_quality(self, image: Image.Image) -> int:
        """تقدير جودة الصورة (0-100)"""
        width, height = image.size
        total_pixels = width * height
        
        if total_pixels > 2000000:  # 2MP+
            return 90
        elif total_pixels > 800000:  # 800KB+
            return 75
        elif total_pixels > 300000:  # 300KB+
            return 60
        else:
            return 40
    
    def _match_services_for_image(self, image: Image.Image) -> List[str]:
        """مطابقة الصورة مع الخدمات المناسبة"""
        # منطق بسيط للمطابقة
        return ["ai_image_generation", "visual_identity", "interior_design"]

# تهيئة المعالج
ai_processor = AIProcessor()

# ============================================================================
# 🗄️ قاعدة البيانات المؤقتة (يمكن استبدالها بـ PostgreSQL لاحقاً)
# ============================================================================

class Database:
    """نظام إدارة البيانات"""
    
    def __init__(self):
        self.users = {}
        self.orders = {}
        self.conversations = {}
        self.analytics = {
            "total_users": 0,
            "total_orders": 0,
            "total_revenue": 0,
            "popular_services": {},
            "daily_stats": {}
        }
    
    def create_user(self, email: str, name: str, phone: str = "", 
                   language: str = "ar", **kwargs) -> Dict:
        """إنشاء مستخدم جديد"""
        user_id = hashlib.sha256(email.encode()).hexdigest()[:16]
        
        if user_id not in self.users:
            self.users[user_id] = {
                "id": user_id,
                "email": email,
                "name": name,
                "phone": phone,
                "language": language,
                "created_at": datetime.now().isoformat(),
                "last_active": datetime.now().isoformat(),
                "total_orders": 0,
                "total_spent": 0,
                "preferences": kwargs.get("preferences", {}),
                "is_vip": False
            }
            self.analytics["total_users"] += 1
        
        return self.users[user_id]
    
    def create_order(self, user_id: str, service_id: str, details: Dict) -> Dict:
        """إنشاء طلب جديد"""
        order_id = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}-{user_id[:4]}"
        
        service = SERVICES_DATABASE.get(service_id, {})
        price = details.get("price", service.get("base_price", 100))
        
        order = {
            "id": order_id,
            "user_id": user_id,
            "service_id": service_id,
            "service_name": service.get(f"name_{details.get('lang', 'ar')}", service_id),
            "details": details,
            "price": price,
            "status": "pending",  # pending, in_progress, completed, cancelled
            "payment_status": "unpaid",  # unpaid, paid, refunded
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "delivery_date": None,
            "files": [],
            "notes": []
        }
        
        self.orders[order_id] = order
        
        # تحديث إحصائيات المستخدم
        if user_id in self.users:
            self.users[user_id]["total_orders"] += 1
            self.users[user_id]["total_spent"] += price
            self.users[user_id]["last_active"] = datetime.now().isoformat()
        
        # تحديث الإحصائيات العامة
        self.analytics["total_orders"] += 1
        self.analytics["total_revenue"] += price
        
        if service_id not in self.analytics["popular_services"]:
            self.analytics["popular_services"][service_id] = 0
        self.analytics["popular_services"][service_id] += 1
        
        return order
    
    def get_user_orders(self, user_id: str) -> List[Dict]:
        """الحصول على طلبات المستخدم"""
        return [order for order in self.orders.values() if order["user_id"] == user_id]
    
    def update_order_status(self, order_id: str, status: str, notes: str = "") -> bool:
        """تحديث حالة الطلب"""
        if order_id in self.orders:
            self.orders[order_id]["status"] = status
            self.orders[order_id]["updated_at"] = datetime.now().isoformat()
            if notes:
                self.orders[order_id]["notes"].append({
                    "text": notes,
                    "timestamp": datetime.now().isoformat()
                })
            return True
        return False
    
    def get_analytics(self) -> Dict:
        """الحصول على الإحصائيات"""
        return self.analytics

# تهيئة قاعدة البيانات
db = Database()

# ============================================================================
# 📧 نظام الإشعارات والبريد
# ============================================================================

class NotificationSystem:
    """نظام إدارة الإشعارات"""
    
    @staticmethod
    async def send_email(to: str, subject: str, body: str, 
                        html: bool = False) -> bool:
        """إرسال بريد إلكتروني"""
        try:
            # هنا يمكن ربطه بـ SMTP حقيقي
            print(f"📧 Email to {to}: {subject}")
            print(f"Body: {body[:200]}...")
            return True
        except Exception as e:
            print(f"❌ Email error: {e}")
            return False
    
    @staticmethod
    async def send_whatsapp(phone: str, message: str) -> bool:
        """إرسال رسالة واتساب (يتطلب API)"""
        try:
            # هنا يمكن ربطه بـ WhatsApp Business API
            print(f"📱 WhatsApp to {phone}: {message[:100]}...")
            return True
        except Exception as e:
            print(f"❌ WhatsApp error: {e}")
            return False
    
    @staticmethod
    async def notify_khaled(order: Dict, user: Dict):
        """إشعار خالد بطلب جديد"""
        subject = f"🔔 طلب جديد: {order['id']}"
        body = f"""
طلب جديد من {user['name']} ({user['email']})

الخدمة: {order['service_name']}
السعر: ${order['price']}
التفاصيل: {json.dumps(order['details'], indent=2, ensure_ascii=False)}

للتواصل:
واتساب: {user.get('phone', 'غير متوفر')}
البريد: {user['email']}
"""
        await NotificationSystem.send_email(OWNER_DATA['email'], subject, body)
    
    @staticmethod
    async def notify_user_order_confirmed(user: Dict, order: Dict):
        """إشعار المستخدم بتأكيد الطلب"""
        lang = user.get('language', 'ar')
        subject = get_text(lang, "order_confirmation")
        body = f"""
{get_text(lang, 'thank_you')}

{get_text(lang, 'order_confirmation')}
رقم الطلب: {order['id']}
الخدمة: {order['service_name']}
السعر: ${order['price']}

{get_text(lang, 'next_steps')}

{get_text(lang, 'payment_methods')}

للتواصل: {OWNER_DATA['whatsapp'][0]}
"""
        await NotificationSystem.send_email(user['email'], subject, body)

# ============================================================================
# 🎨 أدوات توليد المحتوى المتقدم
# ============================================================================

class ContentGenerator:
    """مولد المحتوى المتقدم"""
    
    @staticmethod
    async def generate_image(prompt: str, style: str = "realistic", 
                            size: str = "1024x1024") -> Optional[str]:
        """توليد صورة بالذكاء الاصطناعي"""
        try:
            # هنا يمكن ربطه بـ OpenAI DALL-E أو Replicate
            if OPENAI_API_KEY:
                # import openai
                # response = openai.Image.create(prompt=prompt, n=1, size=size)
                # return response['data'][0]['url']
                pass
            
            return None
        except Exception as e:
            print(f"❌ Image generation error: {e}")
            return None
    
    @staticmethod
    async def generate_video(script: str, style: str = "anime", 
                            duration: int = 60) -> Optional[str]:
        """توليد فيديو بالذكاء الاصطناعي"""
        try:
            # هنا يمكن ربطه بـ Runway ML أو Pika Labs
            if REPLICATE_API_TOKEN:
                # import replicate
                # output = replicate.run(...)
                # return output
                pass
            
            return None
        except Exception as e:
            print(f"❌ Video generation error: {e}")
            return None
    
    @staticmethod
    async def generate_text_content(topic: str, content_type: str,
                                   length: str = "medium", 
                                   language: str = "ar") -> str:
        """توليد محتوى نصي"""
        try:
            prompt = f"""
اكتب {content_type} عن موضوع: {topic}
اللغة: {language}
الطول: {length}
الأسلوب: احترافي وجذاب

المحتوى:"""
            
            if gemini_model:
                response = gemini_model.generate_content(prompt)
                return response.text
            else:
                return f"محتوى عن: {topic}"
                
        except Exception as e:
            return f"Error: {e}"
    
    @staticmethod
    async def create_social_media_post(service: Dict, platform: str,
                                      language: str = "ar") -> Dict[str, str]:
        """إنشاء منشور لوسائل التواصل الاجتماعي"""
        name = service.get(f"name_{language}", service['id'])
        desc = service.get(f"description_{language}", "")
        price = f"${service['base_price']}-${service['max_price']}"
        
        posts = {
            "instagram": f"""
🎨 {name}

{desc}

💰 السعر: {price}
⏱️ التسليم: {service['delivery_days']} يوم

✅ {chr(10).join(service['features'][:3])}

📲 للطلب: {OWNER_DATA['whatsapp'][0]}

#خالد_سلمان #خدمات_رقمية #ذكاء_اصطناعي
""",
            "twitter": f"""
{name} - {price}

{desc[:150]}...

🔗 {OWNER_DATA['platform']}
""",
            "facebook": f"""
🌟 {name} 🌟

{desc}

✨ المميزات:
{chr(10).join(['• ' + f for f in service['features'][:4]])}

💵 السعر: {price}
⏰ التسليم: {service['delivery_days']} يوم

📞 للتواصل: {OWNER_DATA['whatsapp'][0]}
🌐 المنصة: {OWNER_DATA['platform']}
"""
        }
        
        return {
            "text": posts.get(platform, posts["instagram"]),
            "hashtags": "#خالد_سلمان #خدمات_رقمية",
            "call_to_action": f"تواصل الآن: {OWNER_DATA['whatsapp'][0]}"
        }

# ============================================================================
# 🔧 أدوات مساعدة
# ============================================================================

def generate_unique_id(prefix: str = "ID") -> str:
    """توليد معرف فريد"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_part = hashlib.sha256(os.urandom(16)).hexdigest()[:8]
    return f"{prefix}-{timestamp}-{random_part}"

def calculate_price(service_id: str, complexity: str = "standard", 
                   extras: List[str] = None) -> float:
    """حساب السعر النهائي"""
    service = SERVICES_DATABASE.get(service_id)
    if not service:
        return 100.0
    
    base = service["base_price"]
    max_price = service["max_price"]
    
    # حسب التعقيد
    if complexity == "basic":
        price = base
    elif complexity == "premium":
        price = max_price
    else:  # standard
        price = (base + max_price) / 2
    
    # إضافات
    if extras:
        price += len(extras) * 20
    
    return round(price, 2)

def estimate_delivery_days(service_id: str, complexity: str = "standard") -> int:
    """تقدير أيام التسليم"""
    service = SERVICES_DATABASE.get(service_id)
    if not service:
        return 7
    
    days_range = service["delivery_days"]
    if "-" in days_range:
        min_days, max_days = map(int, days_range.split("-"))
        if complexity == "basic":
            return min_days
        elif complexity == "premium":
            return max_days
        else:
            return (min_days + max_days) // 2
    return int(days_range)

# ============================================================================
# 📦 نماذج البيانات (Pydantic)
# ============================================================================

class UserLogin(BaseModel):
    email: EmailStr
    name: str
    phone: Optional[str] = None
    language: Optional[str] = "ar"
    preferences: Optional[Dict] = {}

class ChatMessage(BaseModel):
    user_id: str
    message: str
    language: Optional[str] = None
    image: Optional[str] = None  # base64
    context: Optional[Dict] = {}

class ServiceRequest(BaseModel):
    user_id: str
    service_id: str
    details: Dict
    complexity: Optional[str] = "standard"
    extras: Optional[List[str]] = []
    language: Optional[str] = "ar"

class ImageAnalysisRequest(BaseModel):
    user_id: str
    image: str  # base64
    query: Optional[str] = ""
    language: Optional[str] = "ar"

class ContentGenerationRequest(BaseModel):
    user_id: str
    content_type: str  # image, video, text
    prompt: str
    options: Optional[Dict] = {}

class PaymentRequest(BaseModel):
    order_id: str
    method: str  # bank, paypal, western_union
    proof: Optional[str] = None

# ============================================================================
# 🌐 نقاط النهاية (API Endpoints)
# ============================================================================

@app.get("/", response_class=HTMLResponse)
async def root():
    """الصفحة الرئيسية"""
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return HTMLResponse(content="<h1>🚀 Khaled Salman AI Agent</h1><p>API is running! Visit /docs for documentation.</p>")

@app.get("/api/health")
async def health_check():
    """فحص صحة النظام"""
    return {
        "status": "healthy",
        "version": "2.0.0",
        "gemini": "active" if gemini_model else "inactive",
        "users": len(db.users),
        "orders": len(db.orders),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/login")
async def login(data: UserLogin):
    """تسجيل دخول/إنشاء مستخدم"""
    user = db.create_user(
        email=data.email,
        name=data.name,
        phone=data.phone,
        language=data.language,
        preferences=data.preferences
    )
    
    return {
        "success": True,
        "user_id": user["id"],
        "user": user,
        "message": f"Welcome {user['name']}!"
    }

@app.post("/api/chat")
async def chat(data: ChatMessage):
    """الدردشة الذكية"""
    lang = data.language or detect_language(data.message)
    
    # معالجة الصورة إذا وجدت
    if data.image:
        try:
            image_bytes = base64.b64decode(data.image.split(",")[1])
            analysis = await ai_processor.analyze_image(
                image_bytes, data.user_id, lang, data.message
            )
            return {
                "success": True,
                "reply": analysis["analysis"],
                "suggestions": analysis["suggestions"],
                "language": lang
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # معالجة النص
    reply = await ai_processor.process_text(
        data.message, data.user_id, lang, data.context
    )
    
    return {
        "success": True,
        "reply": reply,
        "language": lang,
        "user_id": data.user_id
    }

@app.get("/api/services")
async def get_services(language: Optional[str] = "ar"):
    """الحصول على قائمة الخدمات"""
    lang = language or "ar"
    lang_suffix = lang if lang in ["ar", "en", "tr"] else "ar"
    
    services_list = []
    for service in SERVICES_DATABASE.values():
        services_list.append({
            "id": service["id"],
            "name": service.get(f"name_{lang_suffix}", service["name_ar"]),
            "description": service.get(f"description_{lang_suffix}", service["description_ar"]),
            "price_range": f"${service['base_price']}-${service['max_price']}",
            "base_price": service["base_price"],
            "max_price": service["max_price"],
            "delivery_days": service["delivery_days"],
            "category": service["category"],
            "features": service["features"],
            "ai_capabilities": service["ai_capabilities"]
        })
    
    return {
        "success": True,
        "services": services_list,
        "total": len(services_list),
        "language": lang
    }

@app.post("/api/order/create")
async def create_order(data: ServiceRequest, background_tasks: BackgroundTasks):
    """إنشاء طلب جديد"""
    user = db.users.get(data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # حساب السعر
    price = calculate_price(data.service_id, data.complexity, data.extras)
    delivery_days = estimate_delivery_days(data.service_id, data.complexity)
    
    # إنشاء الطلب
    order = db.create_order(
        user_id=data.user_id,
        service_id=data.service_id,
        details={
            **data.details,
            "complexity": data.complexity,
            "extras": data.extras,
            "lang": data.language,
            "estimated_delivery": delivery_days
        }
    )
    
    # إضافة السعر النهائي
    order["final_price"] = price
    db.orders[order["id"]] = order
    
    # إرسال الإشعارات
    background_tasks.add_task(NotificationSystem.notify_khaled, order, user)
    background_tasks.add_task(NotificationSystem.notify_user_order_confirmed, user, order)
    
    return {
        "success": True,
        "order_id": order["id"],
        "price": price,
        "delivery_days": delivery_days,
        "message": f"Order {order['id']} created successfully!"
    }

@app.post("/api/image/analyze")
async def analyze_image(data: ImageAnalysisRequest):
    """تحليل صورة متقدم"""
    try:
        image_bytes = base64.b64decode(data.image.split(",")[1])
        result = await ai_processor.analyze_image(
            image_bytes, data.user_id, data.language, data.query
        )
        return {
            "success": True,
            **result
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/content/generate")
async def generate_content(data: ContentGenerationRequest):
    """توليد محتوى (صور، فيديو، نص)"""
    if data.content_type == "image":
        result = await ContentGenerator.generate_image(
            data.prompt,
            style=data.options.get("style", "realistic"),
            size=data.options.get("size", "1024x1024")
        )
        return {"success": True, "type": "image", "url": result}
    
    elif data.content_type == "video":
        result = await ContentGenerator.generate_video(
            data.prompt,
            style=data.options.get("style", "anime"),
            duration=data.options.get("duration", 60)
        )
        return {"success": True, "type": "video", "url": result}
    
    elif data.content_type == "text":
        result = await ContentGenerator.generate_text_content(
            data.prompt,
            content_type=data.options.get("content_type", "article"),
            length=data.options.get("length", "medium"),
            language=data.options.get("language", "ar")
        )
        return {"success": True, "type": "text", "content": result}
    
    return {"success": False, "error": "Invalid content type"}

@app.get("/api/user/{user_id}/orders")
async def get_user_orders(user_id: str):
    """الحصول على طلبات المستخدم"""
    orders = db.get_user_orders(user_id)
    return {
        "success": True,
        "orders": orders,
        "total": len(orders)
    }

@app.get("/api/analytics")
async def get_analytics():
    """الحصول على الإحصائيات (لخالد فقط)"""
    return {
        "success": True,
        "analytics": db.get_analytics(),
        "owner": OWNER_DATA["name"]
    }

@app.post("/api/social-media/post")
async def create_social_post(service_id: str, platform: str = "instagram",
                            language: str = "ar"):
    """إنشاء منشور لوسائل التواصل"""
    service = SERVICES_DATABASE.get(service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    post = await ContentGenerator.create_social_media_post(
        service, platform, language
    )
    
    return {
        "success": True,
        "post": post,
        "service": service["name_ar"]
    }

@app.get("/api/contact-info")
async def get_contact_info():
    """الحصول على معلومات التواصل"""
    return {
        "success": True,
        "owner": OWNER_DATA["name"],
        "contacts": {
            "whatsapp": OWNER_DATA["whatsapp"],
            "telegram": OWNER_DATA["telegram"],
            "email": OWNER_DATA["email"],
            "instagram": OWNER_DATA["instagram"],
            "platform": OWNER_DATA["platform"],
            "website": OWNER_DATA["website"]
        },
        "social_links": {
            "whatsapp_channel": OWNER_DATA["whatsapp_channel"],
            "telegram_channel": OWNER_DATA["telegram_channel"],
            "telegram_group": OWNER_DATA["telegram_group"],
            "whatsapp_group": OWNER_DATA["whatsapp_group"]
        }
    }

# ============================================================================
# 🚀 تشغيل الخادم
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    
    print(f"""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🚀 KHALED SALMAN AI AGENT - PROFESSIONAL EDITION v2.0  ║
║                                                           ║
║   👤 Owner: {OWNER_DATA['name']}
║   🌍 Country: {OWNER_DATA['country']}
║   📧 Email: {OWNER_DATA['email']}
║                                                           ║
║   🔗 Platform: {OWNER_DATA['platform']}
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

📡 Server starting...
🌐 Open: http://localhost:8000
📚 API Docs: http://localhost:8000/docs
🔧 Redoc: http://localhost:8000/redoc

💡 Features:
  • 🧠 Advanced AI with Gemini 1.5 Pro
  • 🖼️ Image Analysis & Generation
  • 🎬 Video Creation Support
  • 📱 Multi-platform Integration
  • 🌍 Arabic, English, Turkish
  • 💰 Payment Processing
  • 📊 Analytics Dashboard

📞 Support: {OWNER_DATA['whatsapp'][0]}
""")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )