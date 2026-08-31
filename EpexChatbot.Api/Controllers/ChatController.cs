using Application.DTOs.Chat;
using Application.Interfaces;
using Domain.Entities;
using Domain.Enums;
using Infrastructure.Identity;
using Infrastructure.Persistence;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EpexChatbot.Api.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    [Authorize]
    public class ChatController : ControllerBase
    {
        private readonly AppDbContext _dbContext;
        private readonly IAgentService _agentService;
        private readonly UserManager<ApplicationUser> _userManager;

        public ChatController(
            AppDbContext dbContext,
            IAgentService agentService,
            UserManager<ApplicationUser> userManager)
        {
            _dbContext = dbContext;
            _agentService = agentService;
            _userManager = userManager;
        }

        [HttpPost]
        public async Task<ActionResult<ChatResponse>> SendMessage(
            ChatRequest request,
            CancellationToken cancellationToken)
        {
            if (string.IsNullOrWhiteSpace(request.Message))
            {
                return BadRequest("Message cannot be empty.");
            }

            var user = await _userManager.GetUserAsync(User);

            if (user is null)
            {
                return Unauthorized();
            }

            Conversation? conversation = null;

            if (request.ConversationId.HasValue)
            {
                conversation = await _dbContext.Conversations
                    .FirstOrDefaultAsync(
                        x => x.Id == request.ConversationId.Value &&
                             x.UserId == user.Id,
                        cancellationToken);

                if (conversation is null)
                {
                    return NotFound("Conversation not found.");
                }
            }
            else
            {
                conversation = new Conversation
                {
                    UserId = user.Id,
                    Title = request.Message.Length > 50
                        ? request.Message[..50]
                        : request.Message
                };

                _dbContext.Conversations.Add(conversation);

                await _dbContext.SaveChangesAsync(
                    cancellationToken);
            }

            var userMessage = new Message
            {
                ConversationId = conversation.Id,
                Role = Domain.Enums.MessageRole.User,
                Content = request.Message
            };

            _dbContext.Messages.Add(userMessage);

            await _dbContext.SaveChangesAsync(
                cancellationToken);

            var aiResponse = await _agentService.SendMessageAsync(
                request.Message,
                cancellationToken);

            var assistantMessage = new Message
            {
                ConversationId = conversation.Id,
                Role = MessageRole.Assistant,
                Content = aiResponse
            };

            _dbContext.Messages.Add(assistantMessage);

            await _dbContext.SaveChangesAsync(
                cancellationToken);

            return Ok(new ChatResponse
            {
                ConversationId = conversation.Id,
                Response = aiResponse
            });
        }
    }
}
