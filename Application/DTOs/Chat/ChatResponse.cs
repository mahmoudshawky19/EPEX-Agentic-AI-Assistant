using System;
using System.Collections.Generic;
using System.Text;

namespace Application.DTOs.Chat
{
    public class ChatResponse
    {
        public int ConversationId { get; set; }

        public string Response { get; set; } = null!;
    }
}
